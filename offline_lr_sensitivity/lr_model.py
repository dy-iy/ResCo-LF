"""In-memory equivalent of transfer/forward/tools/train_logistic.py for one split."""

import warnings

import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


C_VALUES = (0.1, 1.0, 10.0)
TFIDF = dict(analyzer="word", ngram_range=(1, 2), max_features=100000, sublinear_tf=True)


def _scores(gold, pred, k):
    # Same count-based F1 and class order as transfer/forward/tools/runner.py.
    per_class = []
    for i in range(k):
        actual, predicted = gold == i, pred == i
        denom = int(actual.sum() + predicted.sum())
        per_class.append(2 * int((actual & predicted).sum()) / denom if denom else 0.0)
    return sum(per_class) / k, float((pred == gold).mean()), per_class


def fit_lr(train_texts, train_y, valid_texts, valid_y, test_texts, test_y, k):
    """Fit on non-abstained votes and use only validation labels to select C.

    Both source and transfer protocols require every class in the training votes.
    Returned F1 and accuracy values are fractions. valid_f1 is the macro average.
    """
    train_y, valid_y, test_y = map(np.asarray, (train_y, valid_y, test_y))
    for texts, labels, lower in ((train_texts, train_y, -1), (valid_texts, valid_y, 0),
                                 (test_texts, test_y, 0)):
        if (labels.shape != (len(texts),) or not np.issubdtype(labels.dtype, np.integer)
                or np.any(labels < lower) or np.any(labels >= k)):
            raise ValueError("Check split length, label type and class IDs")
    keep = train_y != -1
    y = train_y[keep].astype(int, copy=False)
    counts = np.bincount(y, minlength=k).tolist()
    result = dict(status="skipped_missing_class", counts=counts, selected_c=None,
                  tuning=[], test_f1=None, test_accuracy=None, valid_f1=None,
                  valid_accuracy=None, test_pred=None, valid_pred=None)
    if 0 in counts:
        return result

    vectorizer = TfidfVectorizer(**TFIDF)
    x_train = vectorizer.fit_transform([t for t, use in zip(train_texts, keep) if use])
    x_valid = vectorizer.transform(valid_texts)
    solver = "liblinear" if k == 2 else "lbfgs"
    best_score, best = -1.0, None
    for c in C_VALUES:
        model = LogisticRegression(C=c, solver=solver, max_iter=2000,
                                   random_state=42, class_weight=None)
        with warnings.catch_warnings():
            warnings.simplefilter("error", ConvergenceWarning)
            model.fit(x_train, y)
        macro, accuracy, per_class = _scores(valid_y, model.predict(x_valid), k)
        score = per_class[1] if k == 2 else macro
        result["tuning"].append(dict(C=c, selection_score=score,
                                     macro_f1=macro, accuracy=accuracy))
        if score > best_score:  # Exact ties retain the first, smallest C.
            best_score, best = score, model

    result.update(status="completed", selected_c=best.C,
                  vocabulary_size=len(vectorizer.vocabulary_))
    for split, x, gold in (("valid", x_valid, valid_y),
                           ("test", vectorizer.transform(test_texts), test_y)):
        pred = best.predict_proba(x).argmax(axis=1)
        macro, accuracy, per_class = _scores(gold, pred, k)
        result[split + "_pred"] = pred.tolist()
        result[split + "_f1"] = macro
        result[split + "_accuracy"] = accuracy
        result[split + "_class_f1"] = per_class
    return result
