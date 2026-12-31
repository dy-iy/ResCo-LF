"""在各任务四轮迭代后的保留版上复用 benchmark 的 TF-IDF + LR 训练器。"""

import argparse
from collections import Counter
from importlib import import_module
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True

from datasets import ROOT, TASKS, digest, history, read_json, stage_splits, write_json
from run import load_dataset_tools


AGGREGATORS = ("simple_vote", "Snorkel")


def _train(trainer, version, agg, splits, metadata):
    folder = version / agg
    weak = read_json(folder / "metrics.json")
    labels = list(trainer.CLASS_NAMES)
    if (weak["task"]["dataset"] != metadata["dataset"]
            or weak["task"]["label_mapping"] != metadata["label_mapping"]
            or weak["label_model"]["probability_class_order"] != labels):
        raise ValueError(f"{folder} 的数据集或类别顺序与冻结清单不一致")
    inputs = (version / "lfs.py", folder / "weak_labels.csv", folder / "metrics.json")
    hashes = {p.relative_to(trainer.TASK_DIR).as_posix(): digest(p) for p in inputs}
    hashes.update(trainer.dataset_input_hashes(trainer.data_directory(), (f"{s}.csv" for s in splits)))
    output = folder / "tfidf_lr_results"
    try:
        result = trainer.train_model(version, agg, splits, metadata)
    except ValueError as error:
        # 原训练器在核对版本、划分、ID 和正文后检查类别。只处理缺类，其他错误原样上报。
        if str(error) != "非弃权训练弱标签必须包含任务的全部类别":
            raise
        counts = Counter(r["weak_label"] for r in trainer.read_csv(folder / "weak_labels.csv")
                         if r["split"] == "train")
        used = sum(counts[k] for k in labels)
        if used != weak["train"]["n_labeled"]:
            raise ValueError(f"{folder} 训练弱标签数量不符") from error
        missing = "、".join(metadata["label_mapping"][k] for k in labels if not counts[k])
        reason = f"非弃权训练弱标签缺少 {missing} 类，跳过训练。"
        result = dict(status="skipped_single_class", reason=reason, lf_version=version.name,
                      aggregator=agg, model="tfidf_logistic_regression", input_sha256=hashes,
                      train=dict(total=len(splits["train"]), used=used, abstained_removed=counts["abstain"],
                                 **{k: counts[k] for k in labels}))
        output.mkdir(exist_ok=True)
        (output / "report.md").write_text(f"# {version.name} / {agg} / TF-IDF + LR\n\n{reason}\n", encoding="utf-8")
        print(f"{agg} {reason}", flush=True)
    else:
        if result["input_sha256"] != hashes:
            raise ValueError(f"{folder} 训练期间上游文件发生变化")
        result["status"] = "completed"
    # input_sha256 沿用 benchmark 规范化后的 CSV，另存原始划分哈希用于跨实验核对。
    result["source_csv_sha256"] = metadata["source_csv_sha256"]
    result["label_mapping"] = metadata["label_mapping"]
    write_json(output / "metrics.json", result)
    return result


def train_task(name, data_root, aggregators=AGGREGATORS):
    retained, decisions = history(name)
    if len(decisions) != 4:
        raise ValueError(f"{name} 已记录 {len(decisions)} 轮，需要完成四轮再训练")
    folder = ROOT / name
    metadata = stage_splits(name, data_root)
    tools = load_dataset_tools(folder)
    # 从任务自己的包导入通用训练器，使用本任务的标签、评价和输入路径。
    trainer = import_module(".train_logistic", tools["task"].__package__)
    trainer.TASK_DIR = folder
    splits = trainer.load_data(folder)
    version = folder / "versions" / retained
    print(f"{name} 本域保留版 {retained}", flush=True)
    return {agg: _train(trainer, version, agg, splits, metadata) for agg in aggregators}


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", nargs="+", choices=TASKS, default=list(TASKS))
    parser.add_argument("--aggregator", nargs="+", choices=AGGREGATORS, default=AGGREGATORS)
    args = parser.parse_args()
    previous = os.environ.get("RESCO_DATA_ROOT")
    with TemporaryDirectory(prefix="resco_lr_") as temp:
        os.environ["RESCO_DATA_ROOT"] = temp
        try:
            for name in dict.fromkeys(args.dataset):
                train_task(name, Path(temp), dict.fromkeys(args.aggregator))
        finally:
            if previous is None:
                os.environ.pop("RESCO_DATA_ROOT", None)
            else:
                os.environ["RESCO_DATA_ROOT"] = previous


if __name__ == "__main__":
    main()
