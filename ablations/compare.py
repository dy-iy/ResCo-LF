"""Audit target predictions and compare the five arms over matched directions."""
from collections import Counter
import csv
from math import isclose
from pathlib import Path
from statistics import fmean
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ablations.transfer import (AGGREGATORS, ARMS, DIRECTIONS, REPO, inspect, output_dir,
                                read_json, retained, write_json)

TITLES = {"full": "完整方法", "no_residual": "移除残差引导",
          "no_set_level_selection": "移除集合级选择", "joint_agent": "合并智能体",
          "no_overfit_guard": "移除抗过拟合机制"}


def records(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def check_scores(pred, gold, classes, f1, acc, path):
    if pred.keys() != gold.keys() or set(pred.values()) - set(classes) - {"abstain"}:
        raise ValueError(f"{path} 样本或标签不一致")
    truth, found = Counter(gold.values()), Counter(pred.values())
    tp = Counter(v for i, v in pred.items() if v == gold[i])
    score = fmean(2 * tp[c] / (truth[c] + found[c]) for c in classes)
    if not isclose(score, f1, abs_tol=1e-10) or not isclose(sum(tp.values()) / len(gold), acc, abs_tol=1e-10):
        raise ValueError(f"{path} 指标复算不一致")


def verify_predictions(folder, result):
    """Independently score both weak labels and LR against the original target test CSV."""
    version = folder / "versions/v1"
    config = read_json(folder / "config.json")
    mapping = config["labels"]
    classes = tuple(mapping[str(i)] for i in range(len(mapping)))
    gold = {r["id"]: mapping.get(r["label"], r["label"])
            for r in records(REPO / "data" / result["target"] / "test.csv")}
    if set(gold.values()) != set(classes):
        raise ValueError(f"{folder} 类别顺序或标签错误")
    majority = {}
    with (version / "results/lf_votes.csv").open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        names = next(reader)[2:]
        if len(names) != result["n_lfs"] or len(set(names)) != len(names):
            raise ValueError(f"{folder} 投票矩阵列错误")
        for split, sample, *votes in reader:
            if split != "test":
                continue
            counts = [votes.count(str(i)) for i in range(len(classes))]
            best = max(counts)
            majority[sample] = classes[counts.index(best)] if counts.count(best) == 1 else "abstain"
    for agg, row in result["aggregators"].items():
        path = version / agg
        preds = {r["id"]: r["weak_label"] for r in records(path / "weak_labels.csv") if r["split"] == "test"}
        if agg == "simple_vote" and preds != majority:
            raise ValueError(f"{folder} 多数票与逐条投票不一致")
        n = sum(p != "abstain" for p in preds.values())
        if (row["test_total"] != len(gold) or n != row["test_labeled"]
                or not isclose(n / len(gold), row["coverage"])
                or n and not isclose(sum(v == gold[i] for i, v in preds.items()) / n, row["covered_accuracy"])):
            raise ValueError(f"{path} 覆盖率错误")
        check_scores(preds, gold, classes, row["weak_f1"], row["weak_accuracy"], path)
        lr = path / "tfidf_lr_results"
        if row["lr_status"] == "skipped_single_class":
            if row["lr_f1"] is not None or min(row["lr_training_counts"].values()) > 0:
                raise ValueError(f"{lr} 错误的缺类记录")
            continue
        trials = read_json(lr / "metrics.json")["tuning"]
        if ([t["C"] for t in trials] != [.1, 1., 10.]
                or max(trials, key=lambda t: t["selection_score"])["C"] != row["selected_c"]):
            raise ValueError(f"{lr} 验证集选参不一致")
        predictions = list(records(lr / "test_predictions.csv"))
        if len(predictions) != len(gold) or {r["id"]: r["gold"] for r in predictions} != gold:
            raise ValueError(f"{lr} 测试标签不一致")
        check_scores({r["id"]: r["prediction"] for r in predictions},
                     gold, classes, row["lr_f1"], row["lr_accuracy"], lr)


def read_all():
    rows = {}
    for arm in ARMS:
        root = output_dir(arm)
        arm_report = read_json(root / "summary.json")
        if arm_report["missing"] or set(arm_report["directions"]) != set(DIRECTIONS):
            raise ValueError(f"{arm} 缺少迁移方向")
        rows[arm] = {}
        for key, (group, source, _) in DIRECTIONS.items():
            path = root / group / key
            result = inspect(arm, key, retained(arm, source), path)
            if result != arm_report["directions"][key] or result != read_json(path / "summary.json"):
                raise ValueError(f"{path} 与汇总不一致，请先用 --only-report 刷新")
            verify_predictions(path, result)
            rows[arm][key] = result["aggregators"]
        print(f"{arm} verified {len(rows[arm])} directions", flush=True)
    return rows


def paired(values, reference, directions, metric):
    diffs = {k: values[k][metric] - reference[k][metric] for k in directions}
    # Multiple targets may share one LF synthesis trajectory (YouTube).
    groups = {}
    for k in directions:
        groups.setdefault(DIRECTIONS[k][1], []).append(k)
    source_deltas = {s: fmean(diffs[k] for k in keys) for s, keys in groups.items()}
    loo = {s: fmean(d for k, d in source_deltas.items() if k != s) for s in groups}
    return dict(n=len(diffs), mean=fmean(values[k][metric] for k in directions),
                delta=fmean(diffs.values()), wins=sum(x > 1e-10 for x in diffs.values()),
                ties=sum(abs(x) <= 1e-10 for x in diffs.values()),
                losses=sum(x < -1e-10 for x in diffs.values()), per_direction=diffs,
                source_mean=fmean(fmean(values[k][metric] for k in keys) for keys in groups.values()),
                source_delta=fmean(source_deltas.values()), source_deltas=source_deltas, omit_one_source=loo)


def pct(v):
    return "—" if v is None else f"{v:.2%}"


def counts(stats):
    return f"{stats['wins']} / {stats['ties']} / {stats['losses']}"


def delta(v):
    return f"{100*v:+.2f}"


def report(data):
    links = {a: ("full_transfer" if a == "full" else f"../{a}/transfer") for a in ARMS}
    lines = ["# ResCo-LF 四轮消融与双向迁移", "",
             "13 个源任务组成 7 组双向实验。各源任务在自己的开发集上依次验收四轮，每轮至多保留 5 项编辑。"
             "YouTube 向两个目标迁移时共用一份保留脚本。14 个方向等权，数值均由目标测试集逐条预测复算。", "",
             "表中 Δ 为消融减完整方法，单位为百分点。胜、平、负按未四舍五入的 Macro-F1 与完整方法配对计算。"
             "全量弱标 F1 将弃权计入漏判。覆盖率指有最终标签的比例，已覆盖准确率只计有输出的样本。", "",
             "多数票直接迁移不需要目标标签。Snorkel 用目标验证集估计类别先验。"
             "下游 LR 在目标无标签训练集的非弃权样本上学习，按目标验证集从 C ∈ {0.1, 1, 10} 选参。"
             "LR 主表取五组都能训练的共同方向，训练缺类记为 —，预测单类保留实际分数。", "",
             "[实验设置](README.md) · [源任务验收与用量](training_audit.md) · [逐方向数据](scores.csv) · [配对差值](comparison.json)", ""]
    lines += ["两项事后诊断分别分析了 [YouTube → SMS 的两条新增规则](youtube_sms.md)和 "
              "[CMSB → EDOS 对残差消融均值的影响](cmsb_edos.md)。", ""]
    result = {"sources": {}}
    lines += ["## 源任务结果", "",
              "13 个源测试集等权，YouTube 只计算一次。LF 数为保留脚本中的平均规则条数。"
              "下方迁移主表按目标方向等权，另列按源任务等权的敏感性分析。", "",
              "| 实验 | LF 数 | 多数票弱标 F1 | Snorkel 弱标 F1 |",
              "|---|---:|---:|---:|"]
    for arm in ARMS:
        sources = {}
        for key, (_, source, _) in DIRECTIONS.items():
            row = data[arm][key]
            values = {name: row[name]["source_f1"] for name in AGGREGATORS}
            values["n_lfs"] = row["simple_vote"]["n_lfs"]
            if sources.setdefault(source, values) != values:
                raise ValueError(f"{arm}/{source} 源域对照不一致")
        if len(sources) != 13:
            raise ValueError(f"{arm} 源任务数不符")
        means = {key: fmean(v[key] for v in sources.values()) for key in (*AGGREGATORS, "n_lfs")}
        result["sources"][arm] = dict(tasks=sources, means=means)
        label = TITLES[arm] if arm == "full" else f"[{TITLES[arm]}](../{arm}/domain_summary.md)"
        lines.append(f"| {label} | {means['n_lfs']:.2f} | {pct(means['simple_vote'])} | {pct(means['Snorkel'])} |")
    lines.append("")
    for agg in AGGREGATORS:
        view = {a: {k: row[agg] for k, row in data[a].items()} for a in ARMS}
        common = [k for k in DIRECTIONS if all(view[a][k]["lr_f1"] is not None for a in ARMS)]
        result[agg] = dict(common_lr=common, arms={})
        lines += [f"## {'多数票' if agg == 'simple_vote' else 'Snorkel'}", "",
                  f"| 实验 | 覆盖率 | 已覆盖准确率 | 弱标 F1 | Δ | 胜 / 平 / 负 | LR F1（{len(common)} 方向） | Δ | 胜 / 平 / 负 |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        notes = []
        for arm, v in view.items():
            weak = paired(v, view["full"], DIRECTIONS, "weak_f1")
            lr = paired(v, view["full"], common, "lr_f1")
            coverage = fmean(r["coverage"] for r in v.values())
            ca = [r["covered_accuracy"] for r in v.values() if r["test_labeled"]]
            single = [k for k, r in v.items() if r["lr_f1"] is not None and
                      sum(n > 0 for n in r["lr_predicted_counts"].values()) == 1]
            skipped = [k for k, r in v.items() if r["lr_f1"] is None]
            result[agg]["arms"][arm] = dict(coverage=coverage, covered_accuracy=fmean(ca), covered_n=len(ca),
                                            weak=weak, lr=lr, skipped=skipped, single_prediction=single)
            label = f"[{TITLES[arm]}]({links[arm]}/report.md)"
            details = lambda s: "— | —" if arm == "full" else f"{delta(s['delta'])} | {counts(s)}"
            lines.append(f"| {label} | {pct(coverage)} | {pct(fmean(ca))} | {pct(weak['mean'])} | "
                         f"{details(weak)} | {pct(lr['mean'])} | {details(lr)} |")
            if skipped:
                notes.append(f"- {TITLES[arm]}在 {'、'.join(skipped)} 因训练弱标签缺类，无法训练 LR。")
            if single:
                notes.append(f"- {TITLES[arm]}在 {'、'.join(single)} 的 LR 仅预测一个类别。")
            if len(ca) != len(v):
                notes.append(f"- {TITLES[arm]}有 {len(ca)} 个方向产生弱标签，已覆盖准确率按这些方向平均。")
        lines.extend(["", *notes, ""])
        lines += ["### 按源任务等权复核", "",
                  "先对同一源任务的目标取平均，再给各源相同权重。这样 YouTube 的脚本只计一份权重。"
                  "最后一项逐次去掉一个源任务，展示剩余来源的弱标平均差值范围。跨过零表示差值方向对任务选择敏感。", "",
                  "| 实验 | 弱标 F1 | Δ | LR F1 | Δ | 去掉任一源后弱标 Δ 范围 |",
                  "|---|---:|---:|---:|---:|---:|"]
        for arm, pair in result[agg]["arms"].items():
            weak, lr = pair["weak"], pair["lr"]
            lo = weak["omit_one_source"].values()
            interval = f"{delta(min(lo))} 至 {delta(max(lo))}" if arm != "full" else "—"
            dw, dl = (delta(r["source_delta"]) if arm != "full" else "—" for r in (weak, lr))
            lines.append(f"| {TITLES[arm]} | {pct(weak['source_mean'])} | {dw} | "
                         f"{pct(lr['source_mean'])} | {dl} | {interval} |")
        lines.append("")
        for field, title in (("weak_f1", "直接弱标"), ("lr_f1", "目标域 TF-IDF + LR")):
            lines += [f"### {title} Macro-F1", "", "| 方向 | " + " | ".join(TITLES[a] for a in ARMS) + " |",
                      "|---|" + "---:|" * len(ARMS)]
            for k, (group, _, _) in DIRECTIONS.items():
                vals = [view[a][k][field] for a in ARMS]
                best = max((v for v in vals if v is not None), default=None)
                cells = []
                for a, v in zip(ARMS, vals):
                    val = f"**{pct(v)}**" if v is not None and v == best else pct(v)
                    cells.append(f"[{val}]({links[a]}/{group}/{k}/report.md)")
                lines.append("| " + k.replace("_to_", " → ") + " | " + " | ".join(cells) + " |")
            lines.append("")
    lines += ["## 解读范围", "", "每组每个源任务只有一条生成轨迹，两个方向可能共享语料，"
              "各组候选、保留规则数和实际 Token 用量也会变化。差值描述这批实验，不能单独证明统计显著性或跨域因果关系。",
              "移除抗过拟合机制同时停用新增规则命中门槛、开发集分折波动惩罚和训练投票冲突惩罚，结果只能归于三项的整体变化。", ""]
    write_json(HERE / "comparison.json", result)
    (HERE / "comparison.md").write_text("\n".join(lines), encoding="utf-8")
    fields = ("coverage", "covered_accuracy", "weak_f1", "lr_f1", "lr_status", "selected_c",
              "weak_accuracy", "lr_accuracy", "test_total", "test_labeled", "train_total", "train_labeled",
              "source_f1", "n_lfs", "conflict_rate")
    with (HERE / "scores.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["arm", "group", "direction", "aggregator", *fields])
        for arm, results in data.items():
            for key, row in results.items():
                for agg, scores in row.items():
                    writer.writerow([arm, DIRECTIONS[key][0], key, agg, *(scores[k] for k in fields)])


if __name__ == "__main__":
    report(read_all())
