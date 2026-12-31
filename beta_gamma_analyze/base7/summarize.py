"""Verify the nine 7-task/10-direction cells and publish their tables and heatmap.

Read-only with respect to the original study. Never fit a model or request candidates.
Run from the repository root: python -B -X utf8 beta_gamma_analyze/base7/summarize.py
"""
from collections import Counter
import csv
import os
from pathlib import Path
from statistics import fmean
import sys

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
STUDY = OUT.parent
sys.path.insert(0, str(STUDY.parent))
from beta_gamma_analyze import live_lr as lr

YCS = "Youtube_Collusion_Scam"
BASE = ("SMS", "YouTube", "IMDb", "Yelp", "AGnews", "EDOS", YCS)
EXTRA = ("SMS", YCS)


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def write_csv(name, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def check(ok, item):
    if not ok:
        raise ValueError(f"无法核对 {item}")


def key(row):
    return float(row["beta"]), float(row["gamma"])


def source_row(cell, name):
    home = lr.ROOT / "benchmark" if cell == lr.DEFAULT else STUDY / f"{cell[0]}_{cell[1]}"
    version, accepted = lr.retained(cell, home / name)
    metrics = version / lr.AGG / "tfidf_lr_results/metrics.json"
    # The cache reader verifies hashes of the retained LF, weak labels, and split.
    result = lr.source_lr(version, train=False)
    check(result.get("status", "completed") == "completed", metrics)
    return dict(beta=cell[0], gamma=cell[1], domain="source", source=name, dataset=name,
                case=name, status="completed", lr_f1_pct=100 * result["test"]["macro_f1"],
                accuracy_pct=100 * result["test"]["accuracy"],
                C=result["config"]["logistic_regression"]["C"], train_size=result["train"]["used"],
                source_version=version.name, accepted=accepted,
                origin="archive_4" if cell == lr.DEFAULT else "live_4",
                metrics=Path(os.path.relpath(metrics, OUT)).as_posix())


def check_score(row, gold_by_case):
    """Recompute LR test metrics from IDs and predictions, with identical gold across cells."""
    path = OUT / row["metrics"]
    result = lr.read_json(path)
    check(row["status"] == result.get("status", "completed") == "completed"
          and result["aggregator"] == lr.AGG and result["model"] == "tfidf_logistic_regression"
          and int(row["train_size"]) == result["train"]["used"], path)
    selection = "spam_f1" if row["case"] == "SMS" else "selection_score"
    best = max(result["tuning"], key=lambda v: v[selection])
    check(float(row["C"]) == best["C"] == result["config"]["logistic_regression"]["C"], path)
    actual, predicted, hits = Counter(), Counter(), Counter()
    gold = {}
    for sample in read_csv(path.parent / "test_predictions.csv"):
        y, p = sample["gold"], sample["prediction"]
        check(sample["id"] not in gold, path)
        gold[sample["id"]] = y
        actual[y] += 1
        predicted[p] += 1
        if y == p:
            hits[y] += 1
    test = result["test"]
    check(len(gold) == test["n_samples"] > 0 and set(predicted) <= set(actual)
          and gold == gold_by_case.setdefault((row["domain"], row["case"]), gold), path)
    f1 = fmean(2 * hits[k] / (actual[k] + predicted[k]) for k in actual)
    acc = sum(hits.values()) / len(gold)
    check(abs(f1 - test["macro_f1"]) < 1e-11 and abs(acc - test["accuracy"]) < 1e-11
          and abs(f1 * 100 - float(row["lr_f1_pct"])) < 1e-9
          and abs(acc * 100 - float(row["accuracy_pct"])) < 1e-9, path)


def collect():
    original = list(read_csv(STUDY / "by_case.csv"))
    previous = {(key(r), r["domain"], r["case"]): r for r in original}
    check(len(previous) == len(original) == 180, "原始逐项表")
    grid = {}
    details = []
    gold_by_case = {}
    for cell in lr.GRID:
        rows = [source_row(cell, name) for name in BASE]
        for row in rows:
            if row["case"] in EXTRA:
                continue
            old = previous[cell, "source", row["case"]]
            check((STUDY / old["metrics"]).resolve() == (OUT / row["metrics"]).resolve()
                  and old["source_version"] == row["source_version"]
                  and abs(float(old["lr_f1_pct"]) - row["lr_f1_pct"]) < 1e-9, old["metrics"])
        for direction in lr.CASES:
            old = previous[cell, "transfer", direction]
            _, source, target = lr.paths(cell, direction)
            metrics = target / "versions/v1" / lr.AGG / "tfidf_lr_results/metrics.json"
            version, accepted = lr.retained(cell, source)
            check((STUDY / old["metrics"]).resolve() == metrics.resolve()
                  and old["source"] == source.name and old["source_version"] == version.name
                  and int(old["accepted"]) == accepted, metrics)
            rows.append(dict(old, metrics=Path(os.path.relpath(metrics, OUT)).as_posix()))
        for row in rows:
            check_score(row, gold_by_case)
        details.extend(rows)
        record = grid[cell] = dict(beta=cell[0], gamma=cell[1])
        for group, expected in (("source", 7), ("transfer", 10)):
            values = [float(r["lr_f1_pct"]) for r in rows if r["domain"] == group]
            check(len(values) == expected, (cell, group))
            record[group + "_lr_pct"] = fmean(values)
            record[group + "_n"] = len(values)
    check(len(grid) == 9 and len(details) == 153 and len(gold_by_case) == 17, "7 + 10 项评估")
    old_grid = {key(r): r for r in read_csv(STUDY / "grid.csv")}
    for cell, record in grid.items():
        check(abs(record["transfer_lr_pct"] - float(old_grid[cell]["transfer_lr_pct"])) < 1e-9, cell)
        for group in ("source", "transfer"):
            k = group + "_lr_pct"
            record[group + "_delta_pp"] = record[k] - grid[lr.DEFAULT][k]
    return grid, details


def report(grid, rows):
    by_case = {(key(r), r["case"]): r for r in rows if r["domain"] == "source"}
    default = grid[lr.DEFAULT]
    audit = lr.read_json(OUT / "audit.json")
    check((audit["completed"], audit["shared"], audit["live"]) == (16, 16, 48), "补充实验轮数")
    source = [r["source_lr_pct"] for r in grid.values()]
    transfer = [r["transfer_lr_pct"] for r in grid.values()]
    best = max(grid.values(), key=lambda r: r["source_lr_pct"])
    lines = [
        "# β 和 γ 的联合敏感性分析",
        "",
        f"默认配置 β = 0.25、γ = 0.05 的域内平均 Macro-F1 为 **{default['source_lr_pct']:.2f}%**，"
        f"迁移平均 Macro-F1 为 **{default['transfer_lr_pct']:.2f}%**。",
        "",
        "![β 和 γ 对域内与迁移 Macro-F1 的影响](../beta_gamma_live.png)",
        "",
        "*图中黑框标出默认配置。左图为七个基础任务的域内均值，右图为五组配对数据集的十个迁移方向均值。"
        "两个面板分别设定色标，分数均为测试集 Macro-F1（%）。*",
        "",
        "| β | γ | SMS | YCS | 七项域内均值 | Δ 域内 | 十方向迁移均值 | Δ 迁移 |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for cell, r in grid.items():
        values = [f"{cell[0]:g}", f"{cell[1]:g}"]
        values += [f"{by_case[cell, src]['lr_f1_pct']:.2f}" for src in EXTRA]
        for group in ("source", "transfer"):
            values += [f"{r[group + '_lr_pct']:.2f}", f"{r[group + '_delta_pp']:+.2f}" if cell != lr.DEFAULT else "—"]
        if cell == lr.DEFAULT:
            values = [f"**{v}**" if v != "—" else v for v in values]
        lines.append("| " + " | ".join(values) + " |")
    lines.extend([
        "",
        "Δ 表示相对默认配置的变化，单位为百分点。任务或方向等权，差值使用未舍入的分数计算。",
        "",
        f"九组配置的域内均值为 {min(source):.2f}%–{max(source):.2f}%，迁移均值为 "
        f"{min(transfer):.2f}%–{max(transfer):.2f}%。域内均值最高的配置为 β = {best['beta']:g}、"
        f"γ = {best['gamma']:g}。默认组的域内均值与最高值相差 "
        f"{max(source) - default['source_lr_pct']:.2f} 个百分点，迁移均值在本次网格中排名第 "
        f"{1 + sum(x > default['transfer_lr_pct'] for x in transfer)}。",
        "",
        "域内统计涵盖 SMS、YouTube、IMDb、Yelp、AGNews、EDOS A 和 YCS。迁移统计沿用 "
        "YouTube ↔ SenTube、IMDb ↔ Rotten Tomatoes、Yelp ↔ TripAdvisor、AGNews ↔ HuffPost 和 EDOS A ↔ CMSB。"
        "本次只补充 SMS 和 YCS 的八组非默认配置，原有十个迁移方向的分数全部保留。",
        "",
        "每个任务均取前四次尝试验收后保留的规则集，拒绝也计入预算。默认配置沿用原始记录。"
        "各非默认分支共享首轮专家候选，后续按各自的反馈生成候选。采用简单多数投票和 TF-IDF + LR，"
        "正则化参数 C 由开发集选择。每个配置在每个任务上只有一条轨迹，分数差异也包含生成随机性的影响。",
        "",
        f"SMS 和 YCS 共补充 {audit['completed']} 条轨迹。{audit['rounds']} 次尝试中，"
        f"{audit['shared']} 次使用归档首轮候选，{audit['live']} 次重新生成候选，"
        f"{audit['accepted']} 次通过验收。新增 {audit['calls']} 次有用量记录的模型调用，"
        f"共 {audit['tokens']:,} tokens。详见[逐轮记录](rounds.csv)和[实验核验](audit.json)。",
        "",
        "[九组汇总](grid.csv) · [153 条逐项结果](by_case.csv) · [矢量 PDF](../beta_gamma_live.pdf) · "
        "[SVG](../beta_gamma_live.svg) · [汇总脚本](summarize.py)",
    ])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    grid, details = collect()
    summary = report(grid, details)
    # Update the paper figure after verifying both panels. The old figure is in paired10/.
    from beta_gamma_analyze import plot
    write_csv("by_case.csv", details)
    write_csv("grid.csv", list(grid.values()))
    plot.draw(grid)
    (OUT / "结果分析.md").write_text(summary, encoding="utf-8")
    print(summary)
