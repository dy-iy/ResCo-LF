"""读取反向迁移目标的原始固定划分，以及相同划分上的 benchmark 本域结果。"""

from collections import Counter
import csv
from runpy import run_path

import numpy as np

from more_data_benchmark.datasets import REPO, TASKS, read_json, digest


SPLITS = ("train", "valid", "test")
YCS = "Youtube_Collusion_Scam"
SOURCE_NAMES = {
    "ham": "non-spam", "not sexist": "non-sexist",
    "no collusion scam": "non-scam", "collusion scam": "scam",
}


def _target(dataset):
    spec = TASKS[dataset]
    target = spec["reverse_target"]
    folder = REPO / "data" / target
    split = read_json(folder / "split.json")
    # 旧域的 CLASS_NAMES 可能是数字字符串，CLASS_TITLES 才是英文类名。
    task = run_path(str(REPO / "benchmark" / target / "tools/task.py"), run_name=f"_reverse_{target}")
    mapping = dict(zip(task["CLASS_NAMES"], task["CLASS_TITLES"], strict=True))
    aligned = {str(i): SOURCE_NAMES.get(name, name).lower() for i, name in enumerate(mapping.values())}
    if (task["DATASET"] != target or split["dataset"].split("/")[-1] != target
            or split["counts"] != task["SPLIT_COUNTS"] or split["n_samples"] != sum(split["counts"].values())
            or split.get("label_mapping", {"ham": "ham", "spam": "spam"}) != mapping
            or aligned != {key: name.lower() for key, name in spec["labels"].items()}):
        raise ValueError(f"{target} 数据集、样本数或类别顺序与任务定义不一致")

    files = {s: f"{s}.csv" for s in SPLITS}
    if target == YCS:
        files["valid"] = "validation.csv"
    if split.get("csv_filenames", files) != files:
        raise ValueError(f"{target} 划分文件名与固定划分不符")
    hashes = {s: digest(folder / name) for s, name in files.items()}
    if hashes != split["csv_sha256"]:
        raise ValueError(f"{target} 划分文件与 split.json 的 SHA-256 不一致")
    metadata = dict(counts=split["counts"], csv_sha256=hashes, files=files)
    return folder, split, mapping, metadata


def load_reverse_target(dataset):
    """只把 ID 和正文交给迁移流程。验证、测试金标另存为按目标类别顺序编码的数组。"""
    folder, split, mapping, metadata = _target(dataset)
    ycs = folder.name == YCS
    class_ids = {name: i for i, name in enumerate(mapping if ycs else mapping.values())}
    rows, gold, seen, videos = {}, {}, set(), set()
    for part, filename in metadata["files"].items():
        path = folder / filename
        fields = ["id", "text"] if part == "train" else ["id", "text", "label"]
        if ycs:
            fields = ["id", "youtube_code", "text", "label"]
        schema = split.get("csv_schema")
        expected = schema[part] if isinstance(schema, dict) else schema
        items, targets, codes = [], [], set()
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != fields or (expected is not None and expected != fields):
                raise ValueError(f"{path} 列名与固定划分不符")
            for row in reader:
                if (None in row or not row["id"] or row["id"] in seen
                        or not row["text"] or not row["text"].strip()):
                    raise ValueError(f"{path} 存在无效记录或重复 ID")
                seen.add(row["id"])
                # YCS 训练 CSV 含原始标签，显式投影后只保留两个字段。
                items.append({"id": row["id"], "text": row["text"]})
                if ycs:
                    codes.add(row["youtube_code"])
                if part != "train":
                    targets.append(class_ids[row["label"]])
        if len(items) != metadata["counts"][part]:
            raise ValueError(f"{path} 样本数不符")
        if ycs and (not all(codes) or codes & videos or len(codes) != split["video_counts"][part]):
            raise ValueError(f"{path} 视频数不符或存在跨划分视频")
        videos.update(codes)
        rows[part] = items
        if part != "train":
            counts = Counter(targets)
            if {name: counts[i] for name, i in class_ids.items()} != split["class_counts"][part]:
                raise ValueError(f"{path} 类别计数不符")
            gold[part] = np.asarray(targets, dtype=int)
    return rows, gold, tuple(mapping.values()), metadata


def reference_results(dataset):
    """核对已验收版本、聚合器和划分，返回本域全量测试指标。"""
    folder, split, mapping, meta = _target(dataset)
    version = TASKS[dataset]["reference_version"]
    base = REPO / "benchmark" / folder.name / "versions" / version
    decision = read_json(base / "results/decision.json")
    if (decision["candidate_version"] != version or decision["split"] != "valid"
            or decision["accepted"] is not True):
        raise ValueError(f"{base} 不是已验收的目标域版本")
    inputs = {
        f"versions/{version}/lfs.py": digest(base / "lfs.py"),
        "data/split.json": digest(folder / "split.json"),
        **{f"data/{name}": meta["csv_sha256"][s] for s, name in meta["files"].items()},
    }
    results = {}
    for agg in ("simple_vote", "Snorkel"):
        path = base / agg
        weak = read_json(path / "metrics.json")
        if (weak["lf_version"] != version or weak["aggregator"] != agg
                or weak["task"]["dataset"] != folder.name or weak["task"]["label_mapping"] != mapping
                or weak["label_model"]["probability_class_order"] != list(mapping)
                or any(weak["data_split"][k] != split[k] for k in ("dataset", "counts", "csv_sha256"))
                or any(weak[s]["n_samples"] != meta["counts"][s] for s in SPLITS)):
            raise ValueError(f"{path} 弱标签结果与本域版本不一致")
        test = weak["test"]
        result = dict(weak_f1=test["all_samples"]["macro_f1"], weak_accuracy=test["all_samples"]["accuracy"],
                      coverage=test["coverage"], lr_f1=None, lr_accuracy=None)
        lr_path = path / "tfidf_lr_results/metrics.json"
        if lr_path.is_file():
            lr = read_json(lr_path)
            expected = {**inputs, **{f"versions/{version}/{agg}/{name}": digest(path / name)
                                     for name in ("weak_labels.csv", "metrics.json")}}
            if (lr["lf_version"] != version or lr["aggregator"] != agg
                    or lr["model"] != "tfidf_logistic_regression" or lr["input_sha256"] != expected
                    or lr["config"]["class_order"] != list(mapping)
                    or lr["train"]["used"] != weak["train"]["n_labeled"]
                    or lr["test"]["n_samples"] != meta["counts"]["test"]):
                raise ValueError(f"{lr_path} 与本域弱标签或划分不一致")
            result.update(lr_f1=lr["test"]["macro_f1"], lr_accuracy=lr["test"]["accuracy"])
        results[agg] = result
    return results
