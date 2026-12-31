"""在固定目标划分上运行 benchmark 已验收的原版 LF，输出与迁移示例一致的投票记录。"""

import csv
import hashlib
from importlib import import_module
import json
from pathlib import Path
import re
import sys

import numpy as np


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
OUT = ROOT / "evaluation"
FILES = {"train": "train_unlabeled.csv", "valid": "valid.csv", "test": "test.csv"}
sys.path.insert(0, str(REPO))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                    encoding="utf-8", newline="")


def write_csv(path, header, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def source_path(spec):
    source, version = spec["source"], spec["source_version"]
    folder = REPO / "benchmark" / source / "versions" / version
    decision = read_json(folder / "results/decision.json")
    path = folder / "lfs.py"
    if (decision["candidate_version"] != version or decision["accepted"] is not True
            or digest(path) != spec["sha256"]):
        raise ValueError(f"{path} 与已验收的冻结版本不符")
    return path


def source_rules(spec, path=None):
    if path is None:
        path = source_path(spec)
    elif digest(path) != spec["sha256"]:
        raise ValueError(f"{path} 与源脚本不一致，请核对冻结文件")
    source = spec["source"]
    # 整个模块按原样加载，保留 YCS 的发言人解析函数和模块级正则。
    runner = import_module(f"benchmark.{source}.tools.runner")
    lfs = runner.load_lfs(path)
    if len(lfs) != spec["n_lfs"] or runner.CARDINALITY != len(spec["labels"]):
        raise ValueError(f"{source} 的规则数或类别数不符")
    return runner, lfs


def load_target(spec):
    folder = REPO / "data" / spec["target"]
    if read_json(folder / "label.json") != spec["labels"]:
        raise ValueError(f"{folder} 类别定义与迁移清单不符")
    rows, gold, ids = {}, {}, set()
    for split, filename in FILES.items():
        path = folder / filename
        if digest(path) != spec["target_split_sha256"][split]:
            raise ValueError(f"{path} 的 SHA-256 与迁移清单不符")
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            expected = ["id", "text"] if split == "train" else ["id", "text", "label"]
            if reader.fieldnames != expected:
                raise ValueError(f"{path} 列名异常")
            rows[split] = list(reader)
        if len(rows[split]) != spec["counts"][split]:
            raise ValueError(f"{path} 行数不匹配")
        for row in rows[split]:
            if not row["id"] or row["id"] in ids or not row["text"].strip():
                raise ValueError(f"{path} 存在重复 ID 或空值")
            ids.add(row["id"])
        if split != "train":
            gold[split] = np.array([int(row.pop("label")) for row in rows[split]])
            if set(gold[split]) != set(range(len(spec["labels"]))):
                raise ValueError(f"{path} 标签缺失或越界")
    return rows, gold


def metrics(gold, pred, labels):
    """沿用示例的全量 Macro-F1 和类别等权 Q，兼容四分类。"""
    covered, correct = pred != -1, pred == gold
    n, hits, used = len(gold), int(correct.sum()), int(covered.sum())
    by_class = {}
    for c, name in enumerate(labels):
        mask = gold == c
        size, tp = int(mask.sum()), int((mask & correct).sum())
        errors = int((mask & covered & ~correct).sum())
        by_class[name] = dict(n=size, correct=tp, wrong=errors, abstain=size-tp-errors,
                              f1=2 * tp / (size + int((pred == c).sum())), q=(tp-errors) / size)
    return dict(n=n, correct=hits, wrong=used-hits, abstain=n-used,
                accuracy=hits/n, coverage=used/n, precision=hits/used if used else None,
                q=sum(c["q"] for c in by_class.values()) / len(labels),
                f1=sum(c["f1"] for c in by_class.values()) / len(labels), by_class=by_class)


def lf_quality(names, matrices, vote, gold, labels, score):
    """只做冻结后的逐列移除诊断，保留示例 original 组的字段。"""
    matrix = matrices["test"]
    quality = []
    for j, name in enumerate(names):
        col = matrix[:, j]
        n, hits = int((col != -1).sum()), int((col == gold).sum())
        without, _ = vote(np.delete(matrix, j, axis=1))
        removed = metrics(gold, without, labels)
        quality.append(dict(
            lf=name, rewritten=False, test_votes=n, test_correct=hits, original_test_votes=n,
            test_wrong=n-hits, test_accuracy=hits/n if n else None, test_coverage=n/len(gold),
            train_coverage=float((matrices["train"][:, j] != -1).mean()),
            changed_test_votes=0, new_correct_votes=0, new_wrong_votes=0,
            lost_correct_votes=0, removed_wrong_votes=0,
            f1_without=removed["f1"], q_without=removed["q"],
            delta_f1_present=score["f1"]-removed["f1"], delta_q_present=score["q"]-removed["q"],
            f1_reverted=None, q_reverted=None, delta_f1_rewrite=None, delta_q_rewrite=None))
    return quality


def write_details(folder, rows, labels, names, matrices, pred, probs, gold, quality):
    label = {-1: "abstain", **dict(enumerate(labels))}
    columns = ["p_" + re.sub(r"[^a-z0-9]+", "_", name.lower()) for name in labels]
    write_csv(folder / "lf_votes.csv", ["split", "id", *names],
              ([s, row["id"], *line] for s in FILES for row, line in zip(rows[s], matrices[s])))
    write_csv(folder / "lf_quality.csv", quality[0].keys(), (q.values() for q in quality))
    write_csv(folder / "weak_labels.csv", ["split", "id", "weak_label", "label_id", *columns],
              ([s, row["id"], label[p], p, *pr] for s in FILES
               for row, p, pr in zip(rows[s], pred[s], probs[s])))
    write_csv(folder / "predictions.csv", ["split", "id", "gold", "prediction", "original", "utility"],
              ([s, row["id"], label[y], label[p], label[p], 0 if p == -1 else 1 if p == y else -1]
               for s in gold for row, y, p in zip(rows[s], gold[s], pred[s])))


def evaluate(key, spec, runner, lfs, rows, gold):
    labels = tuple(spec["labels"][str(i)] for i in range(runner.CARDINALITY))
    names = [lf.__name__ for lf in lfs]
    matrices, pred, probs = {}, {}, {}
    for split in FILES:
        matrices[split] = runner.apply_lfs(rows[split], lfs)
        pred[split], probs[split] = runner.simple_vote(matrices[split])

    scores = {s: metrics(gold[s], pred[s], labels) for s in gold}
    test = scores["test"]
    quality = lf_quality(names, matrices, runner.simple_vote, gold["test"], labels, test)
    folder = OUT / key / "original/simple_vote"
    folder.mkdir(parents=True, exist_ok=True)
    write_details(folder, rows, labels, names, matrices, pred, probs, gold, quality)
    classes = {-1: "abstain", **dict(enumerate(labels))}
    confusion = {
        name: {"support": test["by_class"][name]["n"],
               **{other: int(((gold["test"] == c) & (pred["test"] == p)).sum())
                  for p, other in classes.items()}}
        for c, name in enumerate(labels)
    }
    states = ("correct", "wrong", "abstain")
    result = {
        **spec, "variant": "original", "folder": folder.relative_to(OUT).as_posix(),
        "weak_labels_sha256": digest(folder / "weak_labels.csv"),
        "changes": [], "inactive_lfs": sum(q["test_votes"] == 0 for q in quality),
        "train": {"n": len(rows["train"]), "coverage": float((pred["train"] != -1).mean())},
        **scores, "test_confusion": confusion,
        "transitions": {f"{a}_to_{b}": test[a] if a == b else 0 for a in states for b in states},
        "largest_lf_effect": max(quality, key=lambda q: q["delta_f1_present"]),
        "rewrite_effects": [],
    }
    write_json(folder / "metrics.json", result)
    return result, pred["train"], labels
