"""把六个已有划分临时映射为 benchmark 的 CSV 和 split.json 格式。"""

from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
TASKS = json.loads((ROOT / "tasks.json").read_text(encoding="utf-8"))
FILES = {"train": "train_unlabeled.csv", "valid": "valid.csv", "test": "test.csv"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                    encoding="utf-8", newline="")


def stage_splits(dataset, data_root, *, archive_root=ROOT):
    """训练只用无标签文件，验证和测试只把数字标签翻译成对应的类别名。"""
    spec = TASKS[dataset]
    src = REPO / "data" / dataset
    dest = data_root / dataset
    dest.mkdir()
    mapping = spec["labels"]
    if read_json(src / "label.json") != mapping:
        raise ValueError(f"{dataset} 类别定义已变化")
    if digest(archive_root / dataset / "versions/v1/lfs.py") != spec["v1_sha256"]:
        raise ValueError(f"{dataset} 起始规则与冻结清单不符")
    counts, hashes, schema, support = {}, {}, {}, {}
    seen = set()
    for split, name in FILES.items():
        path = src / name
        if digest(path) != spec["csv_sha256"][split]:
            raise ValueError(f"{path} 与固定划分不符")
        output = dest / f"{split}.csv"
        fields = ["id", "text"] + ([] if split == "train" else ["label"])
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != fields:
                raise ValueError(f"{path} 应包含 {fields}")
            rows = list(reader)
        for row in rows:
            if not row["id"] or row["id"] in seen or not row["text"].strip() or None in row:
                raise ValueError(f"{path} 含无效记录或跨划分重复 ID")
            seen.add(row["id"])
            if split != "train":
                row["label"] = mapping[row["label"]]
        if split == "train":
            shutil.copyfile(path, output)
        else:
            support[split] = dict(Counter(row["label"] for row in rows))
            if set(support[split]) != set(mapping.values()):
                raise ValueError(f"{path} 缺少类别")
            with output.open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
        counts[split], hashes[split], schema[split] = len(rows), digest(output), fields
    if counts != spec["counts"]:
        raise ValueError(f"{dataset} 样本数与清单不符")
    metadata = dict(dataset=dataset, scheme="preserve_local_source_split_v1", counts=counts,
                    n_samples=sum(counts.values()), csv_schema=schema, class_counts=support,
                    csv_sha256=hashes, label_mapping=mapping, source_files=FILES,
                    source_csv_sha256=spec["csv_sha256"])
    write_json(dest / "split.json", metadata)
    write_json(archive_root / dataset / "split.json", metadata)
    return metadata


def history(dataset):
    """顺序重放通过或拒绝决策，不按测试表现选版。"""
    folder = ROOT / dataset / "versions"
    current, decisions = "v1", []
    for version in sorted((v for v in folder.iterdir() if v.is_dir() and v.name[1:].isdigit()
                           and v.name.startswith("v") and v.name != "v1"), key=lambda v: int(v.name[1:])):
        path = version / "results/decision.json"
        if not path.is_file():
            if all((version / agg / "metrics.json").is_file() for agg in ("simple_vote", "Snorkel")):
                raise ValueError(f"{version} 已有评价但缺少验收决策")
            continue
        item = read_json(path)
        if (version.name != f"v{len(decisions)+2}" or item["candidate_version"] != version.name
                or item["parent_version"] != current or item["split"] != "valid"):
            raise ValueError(f"{path} 验收链不连续")
        decisions.append(item)
        if item["accepted"]:
            current = version.name
    return current, decisions
