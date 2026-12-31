"""用目标训练集硬弱标签拟合 TF-IDF + LR，按目标验证集选择 C。"""

import csv
import re
import warnings

import joblib
import numpy as np
import sklearn
from sklearn.exceptions import ConvergenceWarning
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.pipeline import Pipeline

from evaluate import FILES, digest, read_json, write_csv, write_json
from .runner import classification_metrics


C_VALUES = (0.1, 1.0, 10.0)
TFIDF = dict(analyzer="word", ngram_range=(1, 2), max_features=100000, sublinear_tf=True)


def _training_data(version_dir, aggregator, train, labels, spec):
    folder = version_dir / aggregator
    weak_path, metrics_path, lf_path = folder / "weak_labels.csv", folder / "metrics.json", version_dir / "lfs.py"
    upstream = read_json(metrics_path)
    lf_hash, weak_hash = digest(lf_path), digest(weak_path)
    if (upstream["lf_version"] != version_dir.name or upstream["aggregator"] != aggregator
            or upstream["data_split"]["csv_sha256"] != spec["target_split_sha256"]
            or upstream["transfer"]["target_lfs_sha256"] != lf_hash or lf_hash != spec["sha256"]
            or upstream["weak_labels_sha256"] != weak_hash
            or labels != tuple(spec["labels"][str(i)] for i in range(len(spec["labels"])))):
        raise ValueError(f"{folder} 的上游指标与脚本、弱标签或目标划分不一致")

    codes = {"abstain": -1, **{name: i for i, name in enumerate(labels)}}
    by_id = {}
    with weak_path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["split"] != "train":
                continue
            if row["id"] in by_id or row["weak_label"] not in codes:
                raise ValueError(f"{weak_path} 训练 ID 重复或标签非法")
            by_id[row["id"]] = (row["text"], codes[row["weak_label"]])
    if len(by_id) != len(train) or by_id.keys() != {r["id"] for r in train}:
        raise ValueError(f"{weak_path} 的训练 ID 与目标划分不符")
    texts, targets = [], []
    for row in train:
        text, label = by_id[row["id"]]
        if text != row["text"]:
            raise ValueError(f"{weak_path} 训练正文不一致，ID 为 {row['id']}")
        if label != -1:
            texts.append(text)
            targets.append(label)
    if len(targets) != upstream["train"]["n_labeled"]:
        raise ValueError(f"{weak_path} 的非弃权条数与指标不符")
    hashes = {p.relative_to(version_dir.parents[1]).as_posix(): h for p, h in
              ((weak_path, weak_hash), (metrics_path, digest(metrics_path)), (lf_path, lf_hash))}
    hashes.update({f"data/{spec['target']}/{f}": spec["target_split_sha256"][s] for s, f in FILES.items()})
    return texts, np.asarray(targets, dtype=int), upstream["label_model"], hashes


def _score(gold, pred, labels):
    return {
        **classification_metrics(gold, pred, labels),
        "confusion_matrix": confusion_matrix(gold, pred, labels=range(len(labels))).tolist(),
    }


def train_logistic_for_aggregator(version_dir, aggregator, rows, gold, labels, spec):
    texts, y, label_model, hashes = _training_data(version_dir, aggregator, rows["train"], labels, spec)
    out = version_dir / aggregator / "tfidf_lr_results"
    out.mkdir(parents=True, exist_ok=True)
    counts = dict(zip(labels, np.bincount(y, minlength=len(labels)).tolist()))
    total = len(rows["train"])
    result = {
        "lf_version": version_dir.name, "aggregator": aggregator, "model": "tfidf_logistic_regression",
        "train": dict(total=total, used=len(y), abstained_removed=total-len(y), **counts),
        "input_sha256": hashes,
    }
    distribution = "，".join(f"{name} {count}" for name, count in counts.items())
    lines = [f"# {version_dir.name} / {aggregator} / TF-IDF + LR", "",
             f"训练 {len(y)}/{total} 条，移除弃权 {total-len(y)} 条。训练类别分布为 {distribution}。", ""]
    if 0 in counts.values():
        missing = "、".join(name for name in labels if not counts[name])
        reason = f"非弃权训练弱标签缺少 {missing} 类，跳过训练。"
        result.update(status="skipped_single_class", reason=reason)
        write_json(out / "metrics.json", result)
        (out / "report.md").write_text("\n".join([*lines, reason, ""]), encoding="utf-8")
        return result

    binary = len(labels) == 2
    criterion = f"{labels[1]} F1" if binary else "Macro-F1"
    params = dict(solver="liblinear" if binary else "lbfgs", max_iter=2000, random_state=42, class_weight=None)
    vectorizer = TfidfVectorizer(**TFIDF)
    x_train = vectorizer.fit_transform(texts)
    x_valid = vectorizer.transform([r["text"] for r in rows["valid"]])
    tuning, best, best_score = [], None, -1.0
    for c in C_VALUES:
        model = LogisticRegression(C=c, **params)
        with warnings.catch_warnings():
            warnings.simplefilter("error", ConvergenceWarning)
            model.fit(x_train, y)
        valid = _score(gold["valid"], model.predict(x_valid), labels)
        score = valid[labels[1]]["f1"] if binary else valid["macro_f1"]
        trial = dict(C=c, selection_score=score, macro_f1=valid["macro_f1"], accuracy=valid["accuracy"])
        if binary:
            trial[f"{labels[1]}_f1"] = score
        tuning.append(trial)
        print(f"{aggregator} C={c:g} valid {criterion}={score:.4f}", flush=True)
        if score > best_score:
            best, best_score = model, score

    pipeline = Pipeline([("tfidf", vectorizer), ("logreg", best)])
    result.update(status="completed", tuning=tuning, config={
        "sklearn_version": sklearn.__version__,
        "vectorizer": {**TFIDF, "vocabulary_size": len(vectorizer.vocabulary_)},
        "logistic_regression": {"C": best.C, **params},
        "training_target": "non-abstained train hard weak_label",
        "selection": f"valid {criterion}, ties use first C",
        "prediction": "argmax, no abstention", "class_order": list(labels),
        "upstream_label_model": label_model,
    })
    lines.extend([f"使用词级 1–2 gram，按验证集 {criterion} 选择 C={best.C:g}，随机种子为 42。", "",
                  "| 集合 | 条数 | Accuracy | Macro-F1 | " + " | ".join(f"{n} F1" for n in labels) + " |",
                  "| --- |" + " ---: |" * (3 + len(labels))])
    columns = ["p_" + re.sub(r"[^a-z0-9]+", "_", name.lower()) for name in labels]
    for split in ("valid", "test"):
        probs = pipeline.predict_proba([r["text"] for r in rows[split]])
        pred = probs.argmax(axis=1)
        m = result[split] = _score(gold[split], pred, labels)
        write_csv(out / f"{split}_predictions.csv", ["id", "gold", "prediction", *columns],
                  ([row["id"], labels[g], labels[p], *pr]
                   for row, g, p, pr in zip(rows[split], gold[split], pred, probs)))
        scores = " | ".join(f"{m[name]['f1']:.2%}" for name in labels)
        lines.append(f"| {split} | {m['n_samples']} | {m['accuracy']:.2%} | {m['macro_f1']:.2%} | {scores} |")
    joblib.dump(pipeline, out / "model.joblib", compress=3)
    write_json(out / "metrics.json", result)
    (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return result
