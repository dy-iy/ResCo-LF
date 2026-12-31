"""按方向核算迁移均值，缺类的 LR 单列说明并从 LR 均值中排除。"""

from statistics import mean

from more_data_benchmark.datasets import write_json
from transfer.reverse.reverse_report import AGGREGATORS, _note


FIELDS = ("source_f1", "coverage", "weak_f1", "covered_accuracy", "lr_f1")
TITLES = ("源域弱标 F1", "目标覆盖率", "目标弱标 F1", "已覆盖准确率", "目标 LR F1")


def pct(v):
    return f"{v:.2%}" if v is not None else "—"


def line(label, scores, note):
    return "| " + " | ".join([label, *(pct(scores[f]) for f in FIELDS), note]) + " |"


def header(name):
    return ["| " + " | ".join([name, *TITLES, "备注"]) + " |", "| --- |" + " ---: |" * len(FIELDS) + " --- |"]


def write_direction(folder, result):
    lines = [f"# {result['direction']} · {result['arm']}", "",
             f"源域完成四轮尝试，使用[保留版 {result['source_version']}](versions/v1/lfs.py) 的 "
             f"{result['n_lfs']} 条规则，其中 {result['rules']['active']} 条在目标测试集投过票。", "",
             *header("聚合方式")]
    for name, row in result["aggregators"].items():
        path = f"versions/v1/{name}"
        label = f"[{name}]({path}/report.md) · [LR]({path}/tfidf_lr_results/report.md)"
        lines.append(line(label, row, _note({"transferred": row})))
    lines += ["", "F1 均为全量 Macro-F1。弃权计入真实类漏判。", "",
              "| 聚合方式 | 训练弱标签数 | 测试弱标签数 | LR 所选 C |",
              "| --- | ---: | ---: | ---: |"]
    for name, row in result["aggregators"].items():
        lines.append(f"| {name} | {row['train_labeled']}/{row['train_total']} | "
                     f"{row['test_labeled']}/{row['test_total']} | {row['selected_c'] or '—'} |")
    lines += ["", "[规则诊断](versions/v1/results/lf_quality.csv) · [投票矩阵](versions/v1/results/lf_votes.csv) · "
              "[机器可读指标](summary.json) · [双向汇总](../../report.md)", ""]
    (folder / "report.md").write_text("\n".join(lines), encoding="utf-8")
    write_json(folder / "summary.json", result)


def summary(rows):
    metrics, counts = {}, {}
    for key in (*FIELDS, "covered_f1", "weak_accuracy", "lr_accuracy"):
        values = [row[key] for row in rows if row[key] is not None]
        metrics[key] = mean(values) if values else None
        counts[key] = len(values)
    return dict(n=counts, **metrics)


def write_overview(root, arm, directions, expected):
    root.mkdir(parents=True, exist_ok=True)
    missing = [k for k in expected if k not in directions]
    lines = [f"# {arm} 四轮双向迁移", "", f"已通过校验的方向为 {len(directions)}/{len(expected)}。"
             "各方向等权。覆盖率为聚合后给出标签的测试样本比例，F1 为全量 Macro-F1，弃权计入真实类别的漏判。"
             "单类预测计入结果，缺类无法训练的方向只从 LR 均值中剔除。", "",
             "每项仅用源验证集的前四次决策选定脚本，原样迁移。多数票直接应用，Snorkel 使用目标验证集类别先验，"
             "在目标训练投票上拟合。TF-IDF + LR 在非弃权目标训练样本上拟合，并用目标验证集从 0.1、1、10 中选 C。"
             "测试标签仅用于评价和诊断。", "", "[机器可读结果](summary.json)", ""]
    if missing:
        lines += ["未完成的方向包括 " + "、".join(missing) + "。", ""]
    means = {}
    for name in AGGREGATORS:
        lines += [f"## {name}", "", *header("方向与源版本")]
        groups = {"forward": [], "reverse": [], "all": []}
        for key, result in directions.items():
            row = result["aggregators"][name]
            group = result["group"]
            groups[group].append(row)
            groups["all"].append(row)
            label = f"[{result['direction']}]({group}/{key}/report.md) {result['source_version']}"
            lines.append(line(label, row, _note({"transferred": row})))
        means[name] = {}
        for group, label in (("forward", "正向"), ("reverse", "反向"), ("all", "全部")):
            scores = means[name][group] = summary(groups[group])
            n = scores["n"]
            note = f"弱标 {n['weak_f1']} 组，已覆盖 {n['covered_accuracy']} 组，LR {n['lr_f1']} 组"
            lines.append(line(f"**{label}均值**", scores, note))
        lines.append("")
    write_json(root / "summary.json", dict(arm=arm, missing=missing, means=means, directions=directions))
    (root / "report.md").write_text("\n".join(lines), encoding="utf-8")
