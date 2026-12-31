"""核对冻结规则和输入，比较反向迁移与原 benchmark 同一测试集的表现。"""

import csv
from pathlib import Path
from statistics import mean
import sys

sys.dont_write_bytecode = True
REVERSE_ROOT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(REVERSE_ROOT.parents[1]))

from more_data_benchmark.datasets import ROOT, TASKS, history, read_json, digest, write_json
from transfer.reverse.reverse_data import reference_results


AGGREGATORS = ("simple_vote", "Snorkel")
FIELDS = ("coverage", "weak_f1", "lr_f1")
NOTES = (
    "各列依次给出迁移 / 本域测试结果，Δ 为迁移减本域，单位为百分点。"
    "覆盖率指聚合后给出标签的样本比例。弱标签和 TF-IDF + LR 均报告全量 Macro-F1，"
    "弃权计入真实类别的漏判。单类预测保留实际分数，跳过的训练记为 —。"
)


def _distribution(labels, matrix):
    return dict(zip(labels, map(sum, zip(*matrix, strict=True)), strict=True))


def _transfer(path, config, sha, split):
    data = read_json(path / "metrics.json")
    meta, train, test = data["transfer"], data["train"], data["test"]
    weak_hash = digest(path / "weak_labels.csv")
    labels = data["label_model"]["probability_class_order"]
    if (any(meta[k] != v for k, v in config.items())
            or meta["source_sha256"] != sha or meta["target_lfs_sha256"] != sha
            or meta["labels"] != {str(i): label for i, label in enumerate(labels)}
            or data["lf_version"] != "v1" or data["aggregator"] != path.name
            or data["weak_labels_sha256"] != weak_hash
            or any(data["data_split"][k] != split[k] for k in ("csv_sha256", "counts"))
            or any(data[s]["n_samples"] != n for s, n in split["counts"].items())):
        raise ValueError(f"{path} 的迁移版本、规则、弱标签或目标划分不一致")
    matrix = [[test["confusion"][g][p] for p in labels] for g in labels]
    result = dict(n_lfs=data["n_lfs"], train_labeled=train["n_labeled"], train_total=train["n_samples"],
                  test_labeled=test["n_labeled"], test_total=test["n_samples"], coverage=test["coverage"],
                  weak_f1=test["all_samples"]["macro_f1"], weak_accuracy=test["all_samples"]["accuracy"],
                  weak_predicted_counts=_distribution(labels, matrix), weak_labels_sha256=weak_hash,
                  lr_status="not_run", lr_f1=None, lr_accuracy=None)
    lr_path = path / "tfidf_lr_results/metrics.json"
    if not lr_path.exists():
        return result
    lr = read_json(lr_path)
    prefix = f"versions/v1/{path.name}"
    expected = {"versions/v1/lfs.py": sha, f"{prefix}/weak_labels.csv": weak_hash,
                f"{prefix}/metrics.json": digest(path / "metrics.json")}
    expected.update({f"data/{meta['target_dataset']}/{filename}": split["csv_sha256"][s]
                     for s, filename in data["data_split"]["files"].items()})
    if (lr["lf_version"] != "v1" or lr["aggregator"] != path.name
            or lr["train"]["used"] != train["n_labeled"]
            or lr["input_sha256"] != expected):
        raise ValueError(f"{lr_path} 与迁移弱标签不符")
    result["lr_status"] = lr["status"]
    result["lr_training_counts"] = {label: lr["train"][label] for label in labels}
    if lr["status"] == "skipped_single_class":
        result["reason"] = lr["reason"]
    elif (lr["status"] == "completed" and lr["test"]["n_samples"] == test["n_samples"]
          and lr["config"]["class_order"] == labels):
        result.update(lr_f1=lr["test"]["macro_f1"], lr_accuracy=lr["test"]["accuracy"],
                      lr_predicted_counts=_distribution(labels, lr["test"]["confusion_matrix"]))
    else:
        raise ValueError(f"{lr_path} 的状态、类别顺序或测试条数不符")
    return result


def _rule_counts(version, n_lfs):
    with (version / "results/lf_quality.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != n_lfs:
        raise ValueError(f"{version} 规则质量表行数不符")
    active = sorted((r for r in rows if int(r["目标测试投票数"])),
                    key=lambda r: int(r["目标测试投票数"]), reverse=True)
    return dict(total=n_lfs, active=len(active), most_frequent=active[:3])


def _comparison(transferred, reference):
    delta = {k: 100 * (transferred[k] - reference[k])
             if None not in (transferred[k], reference[k]) else None for k in FIELDS}
    return dict(transferred=transferred, target_reference=reference, delta_pp=delta)


def _direction(folder, dataset, spec):
    final, decisions = history(dataset)
    sha = digest(ROOT / dataset / "versions" / final / "lfs.py")
    version = folder / "versions/v1"
    target = spec["reverse_target"]
    config = read_json(folder / "config.json")
    if (len(decisions) != 4 or config["source_dataset"] != dataset or config["source_version"] != final
            or config["target_dataset"] != target or config["target_reference_version"] != spec["reference_version"]
            or digest(version / "lfs.py") != sha):
        raise ValueError(f"{folder} 的方向、冻结规则或版本与 {dataset} 保留版 {final} 不符")
    reference = reference_results(dataset)
    split = read_json(ROOT.parent / "data" / target / "split.json")
    scores = {agg: _comparison(_transfer(version / agg, config, sha, split), reference[agg])
              for agg in AGGREGATORS}
    return dict(direction=config["direction"], source=dataset, source_version=final, attempts=len(decisions),
                source_sha256=sha, target=target, target_reference_version=spec["reference_version"],
                rules=_rule_counts(version, scores["simple_vote"]["transferred"]["n_lfs"]), aggregators=scores)


def _average(items):
    # LR 跳过的方向也从对应的本域均值中排除，保证差值只比较同一组方向。
    transfer, reference, counts = {}, {}, {}
    for field in FIELDS:
        paired = [r for r in items if r["delta_pp"][field] is not None]
        counts[field] = len(paired)
        transfer[field] = mean(r["transferred"][field] for r in paired) if paired else None
        reference[field] = mean(r["target_reference"][field] for r in paired) if paired else None
    return dict(n=counts, **_comparison(transfer, reference))


def _header(title):
    return [f"| {title} | 覆盖率 | Δ | 弱标签 F1 | Δ | LR F1 | Δ | 备注 |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]


def _note(item):
    if "n" in item:
        return f"弱标签 {item['n']['weak_f1']} 组，LR {item['n']['lr_f1']} 组"
    transfer = item["transferred"]
    notes = []
    if not transfer["test_labeled"]:
        notes.append("测试集全部弃权")
    for key, name in (("weak_predicted_counts", "弱标签"), ("lr_predicted_counts", "LR")):
        active = [label for label, count in transfer.get(key, {}).items() if count]
        if len(active) == 1:
            notes.append(f"{name} 仅预测 {active[0]}")
    if transfer["lr_status"] == "skipped_single_class":
        notes.append(transfer["reason"])
    elif transfer["lr_status"] == "not_run":
        notes.append("尚无 LR 结果")
    return "。".join(notes) or "—"


def _row(title, item):
    cells = [title]
    for field in FIELDS:
        scores = [item[side][field] for side in ("transferred", "target_reference")]
        cells.append(" / ".join("—" if score is None else f"{score:.2%}" for score in scores))
        delta = item["delta_pp"][field]
        cells.append("—" if delta is None else f"{delta:+.2f}")
    return "| " + " | ".join([*cells, _note(item)]) + " |"


def _details(d):
    ref = f"../../../benchmark/{d['target']}/versions/{d['target_reference_version']}"
    lines = [f"# {d['direction']} 反向迁移", "",
             f"源域完成 {d['attempts']} 轮尝试，使用[保留版 {d['source_version']}](versions/v1/lfs.py)。"
             f"本域对照为 [{d['target']} {d['target_reference_version']}]({ref}/lfs.py)。",
             "", NOTES, "", *_header("聚合方式")]
    for agg, item in d["aggregators"].items():
        lines.append(_row(f"[{agg}](versions/v1/{agg}/metrics.json)", item))
    lines += ["", "## 非弃权样本数", "",
              "| 聚合方式 | 训练集 | 测试集 | 本域弱标签 | 迁移 LR |",
              "| --- | ---: | ---: | --- | --- |"]
    for agg, item in d["aggregators"].items():
        w = item["transferred"]
        path = f"versions/v1/{agg}"
        lr = "—" if w["lr_status"] == "not_run" else f"[明细]({path}/tfidf_lr_results/metrics.json)"
        lines.append(f"| [{agg}]({path}/weak_labels.csv) | {w['train_labeled']:,} / {w['train_total']:,} | "
                     f"{w['test_labeled']:,} / {w['test_total']:,} | [明细]({ref}/{agg}/metrics.json) | {lr} |")
    lines += ["", "## 各类样本数", "",
              "| 聚合方式 | 类别 | 训练硬弱标签 | 测试弱标签 | 测试 LR 预测 |",
              "| --- | --- | ---: | ---: | ---: |"]
    for agg, item in d["aggregators"].items():
        result = item["transferred"]
        for name, count in result["weak_predicted_counts"].items():
            tr = result.get("lr_training_counts", {}).get(name, "—")
            lr = result.get("lr_predicted_counts", {}).get(name, "—")
            lines.append(f"| {agg} | {name} | {tr} | {count} | {lr} |")
    rules = d["rules"]
    lines += ["", "## 规则触发情况", "",
              f"{rules['total']} 条规则中有 {rules['active']} 条在目标测试集投过票。"
              "下表按投票数列出前三条，准确率只统计该规则实际投票的样本。"
              "[全部规则](versions/v1/results/lf_quality.csv) · [逐行投票](versions/v1/results/lf_votes.csv)", "",
              "| 规则 | 源验证准确率 | 目标测试投票数 | 目标测试覆盖率 | 目标测试准确率 |",
              "| --- | ---: | ---: | ---: | ---: |"]
    for r in rules["most_frequent"]:
        lines.append(f"| `{r['LF']}` | {r['源域验证准确率']} | {r['目标测试投票数']} | "
                     f"{r['目标测试覆盖率']} | {r['目标测试准确率']} |")
    return "\n".join(lines) + "\n"


def generate_report():
    root = REVERSE_ROOT
    directions = {spec["reverse_key"]: _direction(root / spec["reverse_key"], dataset, spec)
                  for dataset, spec in TASKS.items()}
    averages = {}
    lines = ["# 反向迁移测试结果", "", NOTES, "",
             "每个方向等权。各项均值只纳入迁移和本域分数都可用的方向。[汇总数据](summary.json) · [双向对照](../comparison.md)"]
    for agg in AGGREGATORS:
        lines += ["", f"## {agg}", "", *_header("方向与源版本")]
        for key, d in directions.items():
            title = f"[{d['direction']}]({key}/report.md) {d['source_version']}"
            lines.append(_row(title, d["aggregators"][agg]))
        averages[agg] = _average([d["aggregators"][agg] for d in directions.values()])
        lines.append(_row("**等权均值**", averages[agg]))
    summary = dict(directions=directions, averages=averages)
    for key, d in directions.items():
        (root / key / "report.md").write_text(_details(d), encoding="utf-8")
    write_json(root / "summary.json", summary)
    (root / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return summary


if __name__ == "__main__":
    generate_report()
