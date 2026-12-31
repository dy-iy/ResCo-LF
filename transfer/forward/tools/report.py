"""按方向和聚合方式汇总冻结标注函数的迁移结果。"""

import csv
from collections import Counter
from statistics import mean

from evaluate import digest, read_json, write_json


AGGREGATORS = {"simple_vote": "多数票", "Snorkel": "Snorkel"}
MODELS = {"tfidf_lr": "tfidf_lr_results", "bert": "bert_base_cased_results"}
WEAK_FIELDS = ("lf_coverage", "coverage", "conflict_rate", "full_macro_f1", "full_accuracy",
               "covered_macro_f1", "covered_accuracy")
NOTES = (
    "表中成对分数依次为 Macro-F1 和准确率。全量指标把弃权计为漏判，已覆盖指标只看实际输出的样本。"
    "LF 覆盖率统计至少一条规则投票的样本，冲突率统计收到不同类别投票的样本。"
)


def _distribution(labels, matrix):
    # 混淆矩阵的行是真实类别，列是预测类别。弱标签的弃权列不计入类别数。
    counts = dict(zip(labels, map(sum, zip(*matrix, strict=True)), strict=True))
    active = [name for name, count in counts.items() if count]
    return {"predicted_counts": counts, "single_class": active[0] if len(active) == 1 else None}


def _downstream(folder, model, labels, expected_hash):
    path = folder / MODELS[model] / "metrics.json"
    if not path.is_file():
        return None
    result = read_json(path)
    key = f"versions/v1/{folder.name}/weak_labels.csv"
    if not expected_hash or result.get("input_sha256", {}).get(key) != expected_hash:
        return {"status": "stale"}
    if result.get("status") == "skipped_single_class":
        return {"status": "skipped_single_class", "reason": result.get("reason")}
    test = result["test"]
    metrics = dict(status="completed", accuracy=test["accuracy"], macro_f1=test["macro_f1"],
                   **_distribution(labels, test["confusion_matrix"]))
    if model == "tfidf_lr":
        metrics["best_C"] = result["config"]["logistic_regression"]["C"]
    return metrics


def _collect(folder, labels):
    data = read_json(folder / "metrics.json")
    if digest(folder / "weak_labels.csv") != data["weak_labels_sha256"]:
        raise ValueError(f"{folder} 弱标签已变动，请重跑该方向")
    train, test = data["train"], data["test"]
    matrix = [[test["confusion"][gold][pred] for pred in labels] for gold in labels]
    weak = dict(n_lfs=data["n_lfs"], train_labeled=train["n_labeled"], train_total=train["n_samples"],
                test_labeled=test["n_labeled"], test_total=test["n_samples"],
                lf_coverage=test["lf_coverage"], coverage=test["coverage"], conflict_rate=test["conflict_rate"],
                full_accuracy=test["all_samples"]["accuracy"], full_macro_f1=test["all_samples"]["macro_f1"],
                covered_accuracy=test["covered_only"]["accuracy"], covered_macro_f1=test["covered_only"]["macro_f1"],
                **_distribution(labels, matrix))
    return {"weak": weak, **{m: _downstream(folder, m, labels, data.get("weak_labels_sha256")) for m in MODELS}}


def _averages(items):
    def average(rows, fields):
        result = {"n": len(rows)}
        for key in fields:
            values = [r[key] for r in rows if r[key] is not None]
            result[key] = mean(values) if values else None
        return result

    scores = {"weak": average([item["weak"] for item in items], WEAK_FIELDS)}
    for model in MODELS:
        completed = [i[model] for i in items if i[model] and i[model]["status"] == "completed"]
        scores[model] = average(completed, ("macro_f1", "accuracy"))
    return scores


def _pct(x):
    return "—" if x is None else f"{x:.2%}"


def _pair(item, prefix=""):
    if not item or item.get("n") == 0:
        return "—"
    if item.get("status") == "stale":
        return "弱标签不匹配"
    if item.get("status") == "skipped_single_class":
        return "训练弱标签缺类，跳过"
    scores = f"{_pct(item[prefix + 'macro_f1'])} / {_pct(item[prefix + 'accuracy'])}"
    if item.get("single_class") and prefix != "full_":
        scores += f" **仅预测 {item['single_class']}**"
    if not prefix and "n" in item:
        scores += f"（{item['n']} 组）"
    return scores


def _header(title):
    return [
        f"| {title} | LF 覆盖率 | 输出覆盖率 | 冲突率 | 弱标签全量 | 弱标签已覆盖 | TF-IDF + LR | BERT |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]


def _row(title, item):
    w = item["weak"]
    return (f"| {title} | {_pct(w['lf_coverage'])} | {_pct(w['coverage'])} | {_pct(w['conflict_rate'])} | "
            f"{_pair(w, 'full_')} | {_pair(w, 'covered_')} | {_pair(item['tfidf_lr'])} | {_pair(item['bert'])} |")


def _save(folder, lines, summary):
    write_json(folder / "summary.json", summary)
    (folder / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def _direction(folder, spec):
    direction = read_json(folder / "config.json")["direction"]
    version = folder / "versions/v1"
    if digest(version / "lfs.py") != spec["sha256"]:
        raise ValueError(f"{folder} 冻结脚本与清单不一致")
    labels = [spec["labels"][str(i)] for i in range(len(spec["labels"]))]
    bundle = {agg: _collect(version / agg, labels) for agg in AGGREGATORS}
    with (version / "results/lf_quality.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    counts = Counter(row["迁移状态"] for row in rows)
    summary = dict(experiment=folder.name, direction=direction, source=spec["source"],
                   source_version=spec["source_version"], target=spec["target"], labels=labels,
                   target_reference=None, transferred=bundle, lf_status_counts=dict(counts))
    lines = [
        f"# {direction} 正向迁移", "",
        f"直接使用 [`{spec['source']} {spec['source_version']}`](versions/v1/lfs.py) 的 "
        f"{len(rows)} 条规则。[汇总数据](summary.json) · [逐条规则明细](versions/v1/results/lf_quality.csv)", "",
        "## 目标测试集", "", *_header("聚合方式"),
        *[_row(f"[{title}](versions/v1/{agg}/metrics.json)", bundle[agg]) for agg, title in AGGREGATORS.items()],
        "", NOTES, "", "## 输出数量", "",
        "测试预测数依次对应 " + "、".join(labels) + "。弱标签分布不含弃权。", "",
        "| 聚合方式 | 训练弱标签 / 总数 | 测试弱标签 / 总数 | 弱标签分布 | LR 预测分布 | BERT 预测分布 |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for agg, title in AGGREGATORS.items():
        item = bundle[agg]
        weak = item["weak"]
        distributions = [" / ".join(str(n) for n in (item[k] or {}).get("predicted_counts", {}).values()) or "—"
                         for k in ("weak", *MODELS)]
        lines.append(f"| {title} | {weak['train_labeled']:,} / {weak['train_total']:,} | "
                     f"{weak['test_labeled']:,} / {weak['test_total']:,} | " + " | ".join(distributions) + " |")
    lines += ["", "## 聚合与下游训练明细", ""]
    for agg, title in AGGREGATORS.items():
        path = f"versions/v1/{agg}"
        links = [f"[{title} 弱标签评估]({path}/report.md)", f"[逐条弱标签]({path}/weak_labels.csv)"]
        lr = bundle[agg]["tfidf_lr"]
        if lr and lr["status"] == "completed":
            links += [f"[LR 选参和验证结果（C={lr['best_C']:g}）]({path}/tfidf_lr_results/report.md)",
                      f"[测试预测]({path}/tfidf_lr_results/test_predictions.csv)"]
        elif lr and lr["status"] == "skipped_single_class":
            links.append(f"[{lr['reason']}]({path}/tfidf_lr_results/report.md)")
        lines.append("- " + " · ".join(links))
    lines += [
        "", "## 单条 LF 的迁移表现", "", "，".join(f"{k} {n} 条" for k, n in counts.items()) + "。", "",
        "| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    def coverage(row):
        value = row["目标训练覆盖率"]
        return float(value[:-1]) if value.endswith("%") else -1

    for r in sorted(rows, key=coverage, reverse=True):
        lines.append(f"| `{r['LF']}` | {r['目标域主倾向']} | {r['源域验证准确率']} | {r['源域训练覆盖率']} | "
                     f"{r['目标训练覆盖率']} | {r['目标测试投票数']} | {r['目标测试准确率']} | "
                     f"{r['目标训练冲突率']} | {r['迁移状态']} |")
    _save(folder, lines, summary)
    return summary


def generate_report(root, manifest):
    directions = {key: _direction(root / key, spec) for key, spec in manifest.items()}
    averages = {}
    lines = [
        "# 正向迁移测试结果", "", NOTES, "",
        "每个方向权重相同。下游均值只统计已完成且弱标签校验通过的方向，括号内为方向数。"
        "点击方向查看单条 LF 诊断与测试预测分布。[方法与版本](README.md) · [汇总数据](summary.json) · [双向对照](../comparison.md)",
    ]
    paired = {k: d for k, d in directions.items()
              if all((item["tfidf_lr"] or {}).get("status") == "completed"
                     for item in d["transferred"].values())}
    paired_scores = {agg: _averages([d["transferred"][agg] for d in paired.values()])["tfidf_lr"]
                     for agg in AGGREGATORS}
    if paired:
        mv, sn = paired_scores["simple_vote"], paired_scores["Snorkel"]
        lines.extend(["", f"在两种聚合方式都能训练 LR 的 {len(paired)} 个方向上，"
                      f"多数票和 Snorkel 的下游 Macro-F1 均值分别为 **{mv['macro_f1']:.2%}** 和 "
                      f"**{sn['macro_f1']:.2%}**。"])
    for d in directions.values():
        for agg, item in d["transferred"].items():
            lr = item["tfidf_lr"]
            if lr and lr["status"] == "skipped_single_class":
                lines.extend(["", f"{d['direction']} 的 {agg} 只覆盖了 {item['weak']['train_labeled']:,} "
                              f"条训练样本。{lr['reason']}"])
    for agg, title in AGGREGATORS.items():
        averages[agg] = _averages([d["transferred"][agg] for d in directions.values()])
        heading = title if title == agg else f"{title}（{agg}）"
        lines += ["", f"## {heading}", "", *_header("方向与源版本")]
        for key, d in directions.items():
            name = f"[{d['direction']}]({key}/report.md) {d['source_version']}"
            lines.append(_row(name, d["transferred"][agg]))
        lines.append(_row("**等权均值**", averages[agg]))
    summary = dict(directions=directions, averages=averages,
                   paired_tfidf_lr={"directions": list(paired), "averages": paired_scores})
    _save(root, lines, summary)
    return root / "report.md", summary
