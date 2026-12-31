"""用冻结的 v1 弱标签调用 benchmark 的二分类/四分类 BERT 训练器。"""

from importlib.util import find_spec, module_from_spec
from pathlib import Path

from evaluate import FILES, REPO, digest
from .train_logistic import _training_data


def run_bert(folder, spec, rows, gold, labels, aggregators, extra_args):
    # 为每个方向单独加载训练器，避免多次调用共享任务目录或缓存的数据。
    module_spec = find_spec("benchmark.AGnews.tools.train_bert")
    trainer = module_from_spec(module_spec)
    module_spec.loader.exec_module(trainer)
    trainer.TASK_DIR = folder
    trainer.TASK_NAME = folder.name

    version = folder / "versions/v1"
    ready = []
    for agg in aggregators:
        if agg not in trainer.AGGREGATORS:
            raise ValueError(f"不支持的聚合器 {agg}")
        # 与 LR 共用弱标签哈希、训练 ID、文本及非弃权数校验。
        _, targets, _, _ = _training_data(version, agg, rows["train"], labels, spec)
        present = set(targets)
        missing = [name for i, name in enumerate(labels) if i not in present]
        if missing:
            print(f"{folder.name}/{agg} 训练弱标签缺少 {'、'.join(missing)} 类，跳过 BERT。", flush=True)
            continue
        ready.append(agg)
    if not ready:
        return

    # 仅在验证集、测试集的副本中附加金标。训练文本始终来自 train_unlabeled.csv。
    splits = {"train": rows["train"]}
    for split in ("valid", "test"):
        splits[split] = [dict(row, label=labels[y])
                         for row, y in zip(rows[split], gold[split], strict=True)]
    task = {
        "task": folder.name, "folder": folder, "data_dir": REPO / "data" / spec["target"],
        "splits": splits, "metadata": {"csv_sha256": spec["target_split_sha256"]},
        "names": list(labels), "titles": list(labels),
        "lookup": {name: i for i, name in enumerate(labels)},
    }

    def input_hashes(data_dir, _filenames):
        # load_target 已逐个校验实际文件。避免沿用训练器预设的 train.csv 和 split.json。
        hashes = {(data_dir / name).relative_to(REPO).as_posix(): spec["target_split_sha256"][s]
                  for s, name in FILES.items()}
        adapter = Path(__file__).resolve()
        hashes[adapter.relative_to(REPO).as_posix()] = digest(adapter)
        return hashes

    trainer.load_task = lambda: task
    trainer.dataset_input_hashes = input_hashes
    trainer.main(argv=[*extra_args, "--version", "v1", "--aggregator", *ready])
