"""从早期对照的两个 summary.json 生成结果表。"""

from pathlib import Path
from statistics import mean
import sys

sys.path.insert(1, str(Path(__file__).resolve().parents[1]))

from evaluate import OUT, read_json


def title(key):
    return (key.replace("_to_", " → ").replace("RottenTomatoes", "Rotten Tomatoes")
            .replace("JobScams", "Job Scams").replace("EDOS ", "EDOS A "))


def direct_report(summary):
    avg = summary["averages"]["transfer"]["original"]
    lines = [
        "# 六组单向迁移 · 冻结规则直接投票", "",
        f"六个方向等权平均，测试集全量 Macro-F1 为 **{avg['f1']:.2%}**，"
        f"覆盖率为 **{avg['coverage']:.2%}**，Q 为 **{avg['q']:.4f}**。", "",
        "每条规则一票，忽略弃权票。最高票并列或无票时弃权。"
        "全量 Macro-F1 把弃权计为真实类别的漏判，已覆盖准确率只统计给出预测的样本。"
        "Q 先在每个真实类别内计算（正确数 − 误标数）/ 样本数，再按类别等权平均。", "",
        "[实验说明](../README.md) · [下游 TF-IDF + LR](downstream/report.md) · [完整指标](summary.json)", "",
        "## 目标测试集", "",
        "| 迁移方向 | 源版本 | Macro-F1 | Q | 覆盖率 | 已覆盖准确率 | 正确 / 误标 / 弃权 |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    records, effects = [], []
    for key, runs in summary["directions"].items():
        r = runs["original"]
        t, path, name = r["test"], r["folder"], title(key)
        acc = "—" if t["precision"] is None else f"{t['precision']:.2%}"
        lines.append(f"| [{name}]({path}/metrics.json) | {r['source_version']} | {t['f1']:.2%} | "
                     f"{t['q']:.4f} | {t['coverage']:.2%} | {acc} | "
                     f"{t['correct']:,} / {t['wrong']:,} / {t['abstain']:,} |")
        effect = r["largest_lf_effect"]
        effects.append(f"| {name} | {r['inactive_lfs']} / {r['n_lfs']} | "
                       f"[{effect['lf']}]({path}/lf_quality.csv) | {effect['f1_without']:.2%} | "
                       f"{effect['delta_f1_present']*100:+.2f} |")
        records.append(f"| {name} | {r['train']['coverage']:.2%} | {r['valid']['f1']:.2%} | "
                       f"[弱标签]({path}/weak_labels.csv) · [投票矩阵]({path}/lf_votes.csv) · "
                       f"[验证与测试预测]({path}/predictions.csv) |")
    lines += [
        "", "## 测试集上的逐条规则诊断", "",
        "每次移除一条规则后重新投票。表中列出移除后 Macro-F1 降幅最大的规则。"
        "点击规则名可查看所有规则。诊断结果不参与筛选。", "",
        "| 迁移方向 | 未触发 / 总规则数 | 移除后降幅最大的规则 | 移除后 Macro-F1 | 降幅（百分点） |",
        "| --- | ---: | --- | ---: | ---: |", *effects,
        "", "## 训练集覆盖、验证集表现与明细", "",
        "| 迁移方向 | 训练覆盖率 | 验证 Macro-F1 | 按 split 和 id 关联 |",
        "| --- | ---: | ---: | --- |", *records, "",
    ]
    return "\n".join(lines)


def downstream_report(summary):
    lines = [
        "# 单向迁移 · 下游 TF-IDF + 逻辑回归", "",
        "每组仅用目标训练集中获得非弃权弱标签的文本拟合词表与分类器。"
        "使用词级一元和二元特征、次线性词频，最多保留 100,000 个特征。"
        "固定 C=1、随机种子 42、最大迭代次数 2,000。二分类用 liblinear，四分类用 lbfgs。"
        "目标验证标签不参与调参，测试集全部样本都参与计分。", "",
        "[直接投票结果](../report.md) · [配置、逐类指标与混淆矩阵](summary.json)", "",
        "| 迁移方向 | 训练使用 / 总数 | 训练弱标签分布 | 测试预测分布 | 测试真实分布 | Macro-F1 | 准确率 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    scores, warnings = [], []
    for key, runs in summary["directions"].items():
        r = runs["original"]
        train, test = r["train"], r["test"]
        counts = " / ".join(f"{v:,}" for v in train["by_class"].values())
        row = f"| {title(key)} | {train['used']:,} / {train['total']:,} | {counts} |"
        if test is None:
            lines.append(row + " 缺少训练类别 | — | — | — |")
            continue
        scores.append(test)
        matrix = test["confusion_matrix"]
        totals = [sum(col) for col in zip(*matrix)]
        if test["n"] in totals:
            label = r["config"]["classes"][totals.index(test["n"])]
            warnings.append(f"- {title(key)} 的 {test['n']:,} 条测试样本全部预测为 `{label}`。")
        predicted = " / ".join(f"{v:,}" for v in totals)
        actual = " / ".join(f"{sum(counts):,}" for counts in matrix)
        lines.append(f"{row} {predicted} | {actual} | {test['f1']:.2%} | {test['accuracy']:.2%} |")
    if scores:
        lines.append(f"| **等权均值（{len(scores)} 组）** | — | — | — | — | "
                     f"**{mean(t['f1'] for t in scores):.2%}** | **{mean(t['accuracy'] for t in scores):.2%}** |")
    lines.extend(["", "各列按[目标类别编号](../../README.md)从 0 开始排列。混淆矩阵的行是真实类别，列是预测类别。", ""])
    if warnings:
        lines.extend(["## 只预测一个类别的方向", "", *warnings, ""])
    return "\n".join(lines)


def write_reports():
    for folder, render in ((OUT, direct_report), (OUT / "downstream", downstream_report)):
        (folder / "report.md").write_text(render(read_json(folder / "summary.json")), encoding="utf-8")


if __name__ == "__main__":
    write_reports()
