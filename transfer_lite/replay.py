"""Replay trusted ResCo-LF archives locally. No LLM requests or file output."""

import argparse
import ast
import csv
import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "benchmark/core"))
from ast_ops import collect_function_errors, read_lfs_ast, validate_single_candidate
from selector import Edit, predict, select, without_length_guard

PAIRS = {
    "SMS": ["YouTube"], "YouTube": ["SMS", "sentube_en"], "sentube_en": ["YouTube"],
    "IMDb": ["rotten_tomatoes"], "rotten_tomatoes": ["IMDb"],
    "Yelp": ["tripadvisor"], "tripadvisor": ["Yelp"],
    "AGnews": ["huffpost_4"], "huffpost_4": ["AGnews"],
    "EDOS": ["cmsb_en"], "cmsb_en": ["EDOS"],
}
LABELS = {
    "ham": 0, "spam": 1, "Negative": 0, "Positive": 1, "not sexist": 0, "sexist": 1,
    "World": 0, "Sports": 1, "Business": 2, "Sci/Tech": 3, "0": 0, "1": 1, "2": 2, "3": 3,
}
METHODS = ("R4", "Q", "Q+pair")


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def rows(dataset, split):
    folder = ROOT / "data" / dataset
    path = folder / (split + ".csv")
    if split == "train" and (folder / "train_unlabeled.csv").exists():
        path = folder / "train_unlabeled.csv"
    x, y = [], []
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            x.append(row["text"])
            if split != "train":
                y.append(LABELS[row["label"]])
    return x, np.asarray(y, dtype=int)


def rules(source):
    names, funcs, _ = read_lfs_ast(source)
    return {n: ast.unparse(funcs[n]) for n in names}


def pool_for_round(res, parent, column):
    raw = load(res / "specialist_candidates.json")["candidates"]
    for c in load(res / "compile_report.json")["candidates"]:
        if c["source_agent"] == "MicroRepair":
            continue
        item = raw[int(c["candidate_id"].split(":")[-1])]
        name, action = item["target"], item["action"]
        assert (name, action) == (c["target"], c["action"])
        code, err = validate_single_candidate(parent, action, name, item["code"])
        if err:
            raise ValueError(err)
        if action == "delete":
            yield Edit(action, name, None), None
            continue
        # Use original source-train support only. Ignore old overfit flags and scores.
        if not c["train_hits"]:
            continue
        code = ast.unparse(ast.parse(code))
        votes = column(code)
        assert int((votes != -1).sum()) == c["valid_hits"]
        alt = without_length_guard(code)
        if alt:
            # A relaxed guard may add votes but must preserve existing ones.
            assert np.all((votes == -1) | (column(alt) == votes))
        yield Edit(action, name, code), Edit(action, name, alt) if alt else None


def fit(dataset, joint=False):
    k = 4 if dataset in ("AGnews", "huffpost_4") else 2
    archive = "benchmark" if dataset[0].isupper() else "more_data_benchmark"
    folder = ROOT / ("joint_agent" if joint else archive) / dataset / "versions"

    def source(version):
        return (folder / version / "lfs.py").read_text(encoding="utf-8-sig")

    start = source("v1")
    _, _, header = read_lfs_ast(start)
    env = {}
    exec(compile(start, "<archived v1>", "exec"), env)

    @lru_cache(None)
    def function(code):
        fn = ast.parse(code).body[0]
        errors = collect_function_errors(fn, {fn.name})
        if errors:
            raise ValueError(errors)
        scope = env.copy()
        exec(compile(code, "<archived LF>", "exec"), scope)
        return scope[fn.name]

    def apply(code, texts):
        v = np.fromiter(map(function(code), texts), dtype=int, count=len(texts))
        if np.any((v < -1) | (v >= k)):
            raise ValueError("Invalid vote")
        return v

    x, gold = rows(dataset, "valid")
    assert len(np.unique(gold)) == k

    @lru_cache(None)
    def column(code):
        return apply(code, x)

    last = "v1"
    plain = paired = rules(start)
    for step in range(2, 6):
        version = f"v{step}"
        res = folder / version / "results"
        decision = load(res / "decision.json")
        assert decision["parent_version"] == last
        assert read_lfs_ast(source(version))[2] == header
        pool, pairs = [], []
        for edit, alternative in pool_for_round(res, source(last), column):
            pool.append(edit)
            if alternative:
                pairs.append(alternative)  # tie within each pair favors the shorter rule
            pairs.append(edit)
        plain = select(plain, pool, gold, column)
        paired = select(paired, pairs, gold, column)
        if decision["accepted"]:
            last = version
    print(f"Frozen {dataset} (reference {last})", flush=True)
    return (rules(source(last)), plain, paired), k, apply, folder / last


def predictions(states, k, apply, texts):
    @lru_cache(None)
    def column(code):
        return apply(code, texts)

    classes = np.arange(k)[:, None]
    return [predict(sum((column(c) == classes).astype(int) for c in s.values())) for s in states]


def metrics(y, p, k):
    tp = np.bincount(y[p == y], minlength=k)
    total = np.bincount(y, minlength=k) + np.bincount(p[p >= 0], minlength=k)
    return [float(np.mean(2 * tp / total)), float(np.mean(p >= 0)),
            float(tp.sum() / max(1, (p >= 0).sum()))]


def downstream(train, weak, test, y, k):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression

    keep = weak >= 0
    if len(set(weak[keep])) != k:
        return [float("nan")] * 2
    vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, max_features=100000)
    x = vec.fit_transform([t for t, use in zip(train, keep) if use])
    xt = vec.transform(test)
    result = []
    for weight in (None, "balanced"):
        model = LogisticRegression(C=1.0, solver="liblinear" if k == 2 else "lbfgs",
                                   max_iter=2000, random_state=42, class_weight=weight)
        model.fit(x, weak[keep])
        result.append(metrics(y, model.predict(xt), k)[0])
    return result


def report(label, results):
    for method, row in zip(METHODS, results):
        print(label, method, *(f"{v * 100:.4f}" for v in row), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lr", action="store_true", help="also train fixed-C target models")
    parser.add_argument("--joint", action="store_true", help="use the six available JointAgent sources")
    parser.add_argument("--source", choices=PAIRS)
    args = parser.parse_args()
    if args.joint and args.source and not args.source[0].isupper():
        parser.error("No JointAgent archive for that source")
    sources, targets = [], []
    print("direction method F1 coverage covered_accuracy" + (" LR balanced_LR" if args.lr else ""))
    for dataset, destinations in PAIRS.items():
        if (args.source and dataset != args.source) or (args.joint and not dataset[0].isupper()):
            continue
        states, k, apply, retained = fit(dataset, args.joint)
        x, y = rows(dataset, "test")
        own = [metrics(y, p, k)[0] for p in predictions(states, k, apply, x)]
        reference = load(retained / "simple_vote/metrics.json")["test"]["all_samples"]["macro_f1"]
        assert np.isclose(own[0], reference, atol=1e-9, rtol=0)
        sources.append(own)
        for target in destinations:
            test, labels = rows(target, "test")
            result = [metrics(labels, p, k) for p in predictions(states, k, apply, test)]
            if args.lr:
                train, _ = rows(target, "train")
                seen = {}
                for row, weak in zip(result, predictions(states, k, apply, train)):
                    key = weak.tobytes()
                    if key not in seen:
                        seen[key] = downstream(train, weak, test, labels, k)
                    row.extend(seen[key])
            report(f"{dataset}->{target}", result)
            targets.append(result)
    print("Source F1 (R4, Q, Q+pair)", np.mean(sources, axis=0) * 100)
    report("Mean", np.mean(targets, axis=0))


if __name__ == "__main__":
    main()
