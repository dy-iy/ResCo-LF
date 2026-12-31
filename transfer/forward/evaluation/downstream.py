"""早期对照实验只用非弃权训练弱标签，固定 C=1。"""

import warnings

import numpy as np
import sklearn
from sklearn.exceptions import ConvergenceWarning
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.pipeline import make_pipeline


def fit_and_score(train, weak, test, gold, labels, metrics):
    k = len(labels)
    if weak.shape != (len(train),) or gold.shape != (len(test),):
        raise ValueError("下游标签与对应划分的样本数不匹配")
    if not np.isin(weak, range(-1, k)).all():
        raise ValueError("训练弱标签超出任务类别范围")

    tfidf = dict(analyzer="word", ngram_range=(1, 2), sublinear_tf=True, max_features=100000)
    lr = dict(C=1.0, solver="liblinear" if k == 2 else "lbfgs", max_iter=2000, random_state=42)
    keep = weak != -1
    counts = np.bincount(weak[keep], minlength=k)
    result = {
        "config": {"sklearn": sklearn.__version__, "tfidf": tfidf, "lr": lr,
                   "tuning": False, "classes": list(labels)},
        "train": {"total": len(train), "used": int(keep.sum()), "abstained": int((~keep).sum()),
                  "by_class": dict(zip(labels, counts.tolist()))},
    }
    if (counts == 0).any():
        return {**result, "status": "missing_class", "test": None}

    model = make_pipeline(TfidfVectorizer(**tfidf), LogisticRegression(**lr))
    texts = [row["text"] for row, use in zip(train, keep) if use]
    with warnings.catch_warnings():
        warnings.simplefilter("error", ConvergenceWarning)
        model.fit(texts, weak[keep])
    pred = model.predict([row["text"] for row in test])
    return {
        **result,
        "status": "ok",
        "vocabulary_size": len(model.steps[0][1].vocabulary_),
        "test": {
            **metrics(gold, pred, labels),
            "confusion_matrix": confusion_matrix(gold, pred, labels=range(k)).tolist(),
        },
    }
