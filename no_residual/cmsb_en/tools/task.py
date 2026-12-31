"""任务描述和标签均来自冻结的六任务清单。"""
import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1]
DATASET = FOLDER.name
SPEC = json.loads((FOLDER.parents[1] / "more_data_benchmark/tasks.json").read_text(encoding="utf-8"))[DATASET]
TASK_DESCRIPTION = SPEC["description"]
SPLIT_COUNTS = SPEC["counts"]
CLASS_NAMES = tuple(str(i) for i in range(len(SPEC["labels"])))
CLASS_TITLES = tuple(SPEC["labels"][i] for i in CLASS_NAMES)
CARDINALITY = len(CLASS_NAMES)
LABEL_IDS = {title: i for i, title in enumerate(CLASS_TITLES)}
LABELS = {-1: "abstain", **dict(enumerate(CLASS_NAMES))}
VALID_VOTES = tuple(LABELS)
LABEL_DESCRIPTION = "、".join(f"{i}={label}" for i, label in enumerate(CLASS_TITLES)) + "，-1=弃权"
TFIDF_CONFIG = {"analyzer": "word", "ngram_range": (1, 2)}


def label_id(value):
    if type(value) is int and 0 <= value < CARDINALITY:
        return value
    if value in LABEL_IDS:
        return LABEL_IDS[value]
    if value in CLASS_NAMES:
        return int(value)
    raise ValueError(f"{DATASET} 无效类别 {value!r}")
