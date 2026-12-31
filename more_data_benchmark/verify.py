"""只读复核本域保留版和反向迁移的投票、弱标签、预测与指标，不重新拟合模型。"""

import argparse
import csv
import os
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"

import joblib
import numpy as np
from sklearn.metrics import confusion_matrix, f1_score
from snorkel.labeling.model import LabelModel

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from more_data_benchmark.datasets import FILES, REPO, ROOT, TASKS, digest, history, read_json
from transfer.reverse.reverse_data import load_reverse_target


def source_data(dataset):
    spec = TASKS[dataset]
    folder = REPO / "data" / dataset
    meta = read_json(ROOT / dataset / "split.json")
    if (read_json(folder / "label.json") != spec["labels"] or meta["label_mapping"] != spec["labels"]
            or meta["counts"] != spec["counts"] or meta["source_csv_sha256"] != spec["csv_sha256"]):
        raise ValueError(f"{dataset} 原始划分与任务清单不符")
    rows, gold = {}, {}
    for part, name in FILES.items():
        path = folder / name
        if digest(path) != spec["csv_sha256"][part]:
            raise ValueError(f"{path} 哈希不符")
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows[part] = list(csv.DictReader(stream))
        if len(rows[part]) != spec["counts"][part]:
            raise ValueError(f"{path} 行数不符")
        if part != "train":
            gold[part] = np.array([int(r.pop("label")) for r in rows[part]])
    # 本域 benchmark 的弱标签和概率列使用数字字符串。
    return rows, gold, tuple(map(str, range(len(spec["labels"])))), meta


def read_votes(base, rows, k):
    path = base / "results/lf_votes.csv"
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        if header[:2] != ["split", "id"] or len(set(header)) != len(header):
            raise ValueError(f"{path} 投票表头错误")
        matrices = {}
        for part, items in rows.items():
            matrix = np.empty((len(items), len(header)-2), dtype=int)
            for i, row in enumerate(items):
                line = next(reader, [])
                if len(line) != len(header) or line[:2] != [part, row["id"]]:
                    raise ValueError(f"{path} {part} 第 {i+1} 行 ID 或列数不符")
                matrix[i] = line[2:]
            if matrix.min() < -1 or matrix.max() >= k:
                raise ValueError(f"{path} 投票值越界")
            matrices[part] = matrix
        if next(reader, None) is not None:
            raise ValueError(f"{path} 存在多余行")
    return matrices


def aggregate(matrix, k, model):
    if model is not None:
        pred, prob = model.predict(matrix, return_probs=True, tie_break_policy="abstain")
        pred[(matrix == -1).all(axis=1)] = -1
        return pred, prob
    votes = np.column_stack([(matrix == i).sum(axis=1) for i in range(k)])
    total = votes.sum(axis=1, keepdims=True)
    prob = np.divide(votes, total, out=np.full(votes.shape, 1/k), where=total > 0)
    pred = votes.argmax(axis=1)
    pred[(votes == votes.max(axis=1, keepdims=True)).sum(axis=1) > 1] = -1
    return pred, prob


def check_score(path, score, gold, pred, k):
    # 显式指定类别，既排除弃权类，又将弃权计入相应真实类别的漏报。
    f1 = f1_score(gold, pred, labels=range(k), average="macro", zero_division=0)
    if not np.isclose(f1, score["macro_f1"], atol=1e-12, rtol=0) or score["accuracy"] != float((gold == pred).mean()):
        raise ValueError(f"{path} 全量 Macro-F1 或准确率与逐行预测不符")


def check_csv(reader, path, expected, probs, tolerance):
    for i, (prefix, p) in enumerate(zip(expected, probs, strict=True)):
        line = next(reader, [])
        if (len(line) != len(prefix)+len(p) or line[:len(prefix)] != prefix
                or not all(abs(float(v)-q) <= tolerance for v, q in zip(line[len(prefix):], p))):
            raise ValueError(f"{path} 样本 {prefix[:2]}（第 {i+1} 条）ID、正文、标签或概率不符")


def check_lr(folder, rows, gold, labels, meta, upstream, train_pred, columns):
    out = folder / "tfidf_lr_results"
    lr = read_json(out / "metrics.json")
    inputs = (folder / "metrics.json", folder / "weak_labels.csv", folder.parent / "lfs.py")
    hashes = {p.relative_to(folder.parents[2]).as_posix(): digest(p) for p in inputs}
    if "transfer" in upstream:
        target = upstream["data_split"]["dataset"]
        hashes.update({f"data/{target}/{fn}": meta["csv_sha256"][s] for s, fn in meta["files"].items()})
    else:
        hashes["data/split.json"] = digest(folder.parents[2] / "split.json")
        hashes.update({f"data/{s}.csv": sha for s, sha in meta["csv_sha256"].items()})
        if lr["source_csv_sha256"] != meta["source_csv_sha256"] or lr["label_mapping"] != meta["label_mapping"]:
            raise ValueError(f"{out} 的原始数据摘要或类别不符")
    counts = {name: int((train_pred == i).sum()) for i, name in enumerate(labels)}
    used = sum(counts.values())
    expected = dict(total=len(train_pred), used=used, abstained_removed=len(train_pred)-used, **counts)
    if (lr["input_sha256"] != hashes or lr["train"] != expected or lr["aggregator"] != folder.name
            or lr["lf_version"] != folder.parent.name):
        raise ValueError(f"{out} 训练数据或上游哈希不符")
    if 0 in counts.values():
        if lr["status"] != "skipped_single_class" or any((out / p).exists() for p in
                ("model.joblib", "valid_predictions.csv", "test_predictions.csv")):
            raise ValueError(f"{out} 训练缺类时未正确跳过")
        return "skipped_single_class"
    if (lr["status"] != "completed" or lr["config"]["class_order"] != list(labels)
            or lr["config"]["upstream_label_model"] != upstream["label_model"]):
        raise ValueError(f"{out} 下游训练状态或类别顺序不符")
    model = joblib.load(out / "model.joblib")
    grid = lr["tuning"]
    best = max(grid, key=lambda trial: trial["selection_score"])
    if ([trial["C"] for trial in grid] != [0.1, 1., 10.] or model.named_steps["logreg"].C != best["C"]
            or lr["config"]["logistic_regression"]["C"] != best["C"]):
        raise ValueError(f"{out} 选参结果不符")
    for part, y in gold.items():
        path = out / f"{part}_predictions.csv"
        probs = model.predict_proba([r["text"] for r in rows[part]])
        pred = probs.argmax(axis=1)
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream)
            expected = ([r["id"], labels[g], labels[p]] for r, g, p in zip(rows[part], y, pred, strict=True))
            if next(reader) != ["id", "gold", "prediction", *columns]:
                raise ValueError(f"{path} 概率列顺序不符")
            check_csv(reader, path, expected, probs, 1e-12)
            if next(reader, None) is not None or lr[part]["confusion_matrix"] != confusion_matrix(y, pred).tolist():
                raise ValueError(f"{path} 行数或混淆矩阵不符")
        check_score(path, lr[part], y, pred, len(labels))
    return "completed"


def verify(base, data, source=None):
    rows, gold, labels, meta = data
    k = len(labels)
    matrices = read_votes(base, rows, k)
    columns = ["p_" + re.sub(r"[^a-z0-9]+", "_", name.lower()) for name in labels]
    for agg in ("simple_vote", "Snorkel"):
        folder = base / agg
        m = read_json(folder / "metrics.json")
        path = folder / "weak_labels.csv"
        if (m["lf_version"] != base.name or m["aggregator"] != agg
                or m["data_split"]["csv_sha256"] != meta["csv_sha256"]
                or m["label_model"]["probability_class_order"] != list(labels)
                or m["n_lfs"] != matrices["train"].shape[1]):
            raise ValueError(f"{path} 版本、类别顺序或数据划分不符")
        if source is not None:
            sha = digest(source / "lfs.py")
            if (m["transfer"]["source_version"] != source.name or m["transfer"]["target_lfs_sha256"] != sha
                    or digest(base / "lfs.py") != sha or digest(path) != m["weak_labels_sha256"]):
                raise ValueError(f"{path} 与保留版规则或弱标签摘要不符")
        model = None
        if agg == "Snorkel":
            model = LabelModel(cardinality=k, verbose=False, device="cpu")
            model.load(str(folder / "snorkel_model.pkl"))
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream)
            if next(reader) != ["split", "id", "text", "weak_label", *columns]:
                raise ValueError(f"{path} 表头不符")
            for part, items in rows.items():
                pred, probs = aggregate(matrices[part], k, model)
                expected = ([part, r["id"], r["text"], labels[p] if p >= 0 else "abstain"]
                            for r, p in zip(items, pred, strict=True))
                check_csv(reader, path, expected, probs, 5.00001e-7)
                used = int((pred >= 0).sum())
                if (m[part]["n_samples"] != len(items) or m[part]["n_labeled"] != used
                        or m[part]["coverage"] != used / len(items)):
                    raise ValueError(f"{path} {part} 行数或覆盖率不符")
                if part == "train":
                    train_pred = pred
                else:
                    check_score(path, m[part]["all_samples"], gold[part], pred, k)
            if next(reader, None) is not None:
                raise ValueError(f"{path} 存在多余行")
        status = "本域弱标签"
        if source is not None or (folder / "tfidf_lr_results").exists():
            status = check_lr(folder, rows, gold, labels, meta, m, train_pred, columns)
        print(f"{folder.relative_to(REPO)} 复核通过，{status}", flush=True)


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", nargs="+", choices=TASKS, default=list(TASKS))
    parser.add_argument("--source-only", action="store_true", help="仅检查本域结果")
    parser.add_argument("--all-versions", action="store_true", help="本域额外检查起始版和所有候选版")
    args = parser.parse_args()
    for dataset in args.dataset:
        version, decisions = history(dataset)
        if len(decisions) != 4:
            raise ValueError(f"{dataset} 尚未完成四轮尝试")
        source = ROOT / dataset / "versions" / version
        data = source_data(dataset)
        versions = ["v1", *(d["candidate_version"] for d in decisions)] if args.all_versions else [version]
        for name in versions:
            verify(source.parent / name, data)
        if not args.source_only:
            base = REPO / "transfer/reverse" / TASKS[dataset]["reverse_key"] / "versions/v1"
            verify(base, load_reverse_target(dataset), source)


if __name__ == "__main__":
    main()
