"""为先前的正向实验补上同目标本域对照，和反向实验放在一起。"""

from pathlib import Path
import sys

sys.dont_write_bytecode = True
TRANSFER = Path(__file__).resolve().parent
sys.path.insert(0, str(TRANSFER.parent))

from more_data_benchmark.datasets import REPO, ROOT, TASKS, digest, read_json, write_json
from more_data_benchmark.reports import generate_report as iterations
from transfer.reverse.reverse_report import (
    AGGREGATORS, NOTES, _average, _comparison, _distribution, _header, _row, _transfer,
    generate_report as reverse_results,
)


def native(dataset, retained, agg):
    folder = ROOT / dataset / "versions" / retained["version"] / agg
    lr = read_json(folder / "tfidf_lr_results/metrics.json")
    weak = retained[agg]
    if (lr["source_csv_sha256"] != TASKS[dataset]["csv_sha256"] or lr["aggregator"] != agg
            or lr["lf_version"] != retained["version"] or lr["label_mapping"] != TASKS[dataset]["labels"]):
        raise ValueError(f"{folder} 的本域下游数据来源不一致")
    for path in (folder / "weak_labels.csv", folder / "metrics.json", folder.parent / "lfs.py"):
        if digest(path) != lr["input_sha256"][path.relative_to(ROOT / dataset).as_posix()]:
            raise ValueError(f"{path} 与训练时不一致")
    result = dict(coverage=weak["coverage"], weak_f1=weak["macro_f1"], lr_f1=None)
    if lr["status"] == "completed":
        labels = [lr["label_mapping"][i] for i in lr["config"]["class_order"]]
        result.update(lr_f1=lr["test"]["macro_f1"],
                      lr_predicted_counts=_distribution(labels, lr["test"]["confusion_matrix"]))
    elif lr["status"] != "skipped_single_class":
        raise ValueError(f"{folder} 缺少下游结果")
    return result


def generate_report():
    tasks = iterations()["tasks"]
    reverse = reverse_results()["directions"]
    root = TRANSFER / "forward"
    pairs = {}
    for key, spec in read_json(root / "manifest.json").items():
        name = spec["target"]
        target, retained = TASKS[name], tasks[name]["retained"]
        src = REPO / "benchmark" / spec["source"] / "versions" / spec["source_version"]
        path = root / key / "versions/v1"
        config = read_json(root / key / "config.json")
        if (spec["source"] != target["reverse_target"] or spec["source_version"] != target["reference_version"]
                or digest(src / "lfs.py") != spec["sha256"] or digest(path / "lfs.py") != spec["sha256"]
                or config["target_dataset"] != name or config["labels"] != target["labels"]):
            raise ValueError(f"{key} 与反向实验的任务或版本不一致")
        scores = {agg: _comparison(_transfer(path / agg, config, spec["sha256"], target),
                                   native(name, retained, agg)) for agg in AGGREGATORS}
        pairs[name] = dict(forward=dict(direction=config["direction"], key=key, aggregators=scores),
                           reverse=dict(key=target["reverse_key"], **reverse[target["reverse_key"]]))
    if pairs.keys() != TASKS.keys():
        raise ValueError("正反向实验未完全配对")
    lines = ["# 双向迁移与同目标本域对照", "", NOTES, "",
             "正向用旧域规则预测新增数据，反向用新增数据的保留版预测旧域。"
             "每行只和同一目标测试集上的本域规则比较。两个方向的测试集和迭代预算不同，均值仅作描述。"
             "下游对照只计算双方都训练成功的配对。备注中的单类预测指迁移模型。", "",
             "[本域迭代](../more_data_benchmark/report.md) · [正向实验](forward/report.md) · "
             "[反向实验](reverse/report.md) · [汇总数据](comparison.json)"]
    averages = {}
    for agg in AGGREGATORS:
        averages[agg] = {}
        lines += ["", f"## {agg}", "", *_header("方向")]
        for pair in pairs.values():
            for side in ("forward", "reverse"):
                d = pair[side]
                lines.append(_row(f"[{d['direction']}]({side}/{d['key']}/report.md)", d["aggregators"][agg]))
        for side, title in (("forward", "正向"), ("reverse", "反向")):
            avg = _average([p[side]["aggregators"][agg] for p in pairs.values()])
            averages[agg][side] = avg
            lines.append(_row(f"**{title}均值**", avg))
    write_json(TRANSFER / "comparison.json", dict(pairs=pairs, averages=averages))
    (TRANSFER / "comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    generate_report()
