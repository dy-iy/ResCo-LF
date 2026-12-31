"""Score the epsilon=0.05 offline replay for the seven tasks and ten directions."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from hashlib import sha256
from pathlib import Path
from statistics import fmean
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
DATA = HERE.parent
sys.path.insert(0, str(DATA))
from label import DIRECTIONS, archived_votes, gr, np, row_hash
from lr_model import fit_lr
from sklearn.metrics import f1_score

EPS = .05
SETTING = "epsilon_0.05"


def sha(values):
    return sha256(values.tobytes()).hexdigest()


def labels_for(item, ids, texts, k):
    """Rebuild both hard-label vectors from their LF columns in fixed training order."""
    src, domain = item["source"], item["domain"]
    start, initial, rounds, retained = gr.archive("full", src)
    trace = gr.read_json(HERE / "replay" / (src + ".json"))
    assert trace["source"] == src
    base, new = (trace["settings"][s] for s in ("default", SETTING))
    assert new["config"] == dict(T=4, B=5, beta=.25, gamma=.05, epsilon=EPS)
    assert len(new["rounds"]) == 4
    assert base["final_rules"] == {n: gr.fingerprint(c) for n, c in retained.items()}
    codes = {gr.fingerprint(c): c for c in initial.values()}
    codes.update({gr.fingerprint(c["code"]): c["code"] for r in rounds for c in r["pool"] if c["code"]})
    states = [tuple(codes[h] for h in result["final_rules"].values()) for result in (base, new)]
    needed = set().union(*states)
    if domain == "source":
        assert src == item["case"] == item["dataset"]
        with np.load(DATA / "source_votes" / (src + ".npz"), allow_pickle=False) as cache:
            assert str(cache["train_digest"]) == row_hash(ids, texts)
            cols = {c: cache[gr.fingerprint(c)][-len(ids):] for c in needed}
    else:
        target, folder = DIRECTIONS[src]
        assert (target, folder.name) == (item["dataset"], item["case"])
        cols = archived_votes(folder / "versions/v1", {"train": ids})["train"]
        assert set(cols) == set(states[0])
        missing = needed - cols.keys()
        if missing:
            env = {}
            exec(compile(start, "<archived initial rules>", "exec"), env)
            for code in sorted(missing):
                cols[code] = gr.cast(code, env, texts)
    return [gr.majority(cols, state, k).astype(np.int8) for state in states]


def score(item):
    domain, case, src, data = (item[x] for x in ("domain", "case", "source", "dataset"))
    ti, tx, _ = gr.split(data, "train")
    vi, vx, vy = gr.split(data, "valid")
    si, sx, sy = gr.split(data, "test")
    loc = DATA / "results" / domain / case
    run = gr.read_json(loc / "metrics.json")
    k = run["k"]
    assert (run["source"], run["dataset"], run["kind"], run["name"]) == (src, data, domain, case)
    assert run["inputs"] == dict(train=row_hash(ti, tx), valid=row_hash(vi, vx),
                                test=row_hash(si, sx), valid_gold=sha(vy), test_gold=sha(sy))
    base, labels = labels_for(item, ti, tx, k)
    with np.load(DATA / "weak_labels" / domain / (case + ".npz"), allow_pickle=False) as w:
        assert w["train_ids"].tolist() == ti and w["test_ids"].tolist() == si
        assert np.array_equal(w["train_default"], base)
        same = next((s for s in run["settings"] if np.array_equal(labels, w["train_" + s])), None)
        if same:
            key = run["settings"][same]["fit"]
            model = run["fits"][key]
            assert np.array_equal(labels, w["train_" + key])
    predictions = {}
    with np.load(loc / "predictions.npz", allow_pickle=False) as p:
        for split, ids, gold in (("valid", vi, vy), ("test", si, sy)):
            assert p[split + "_ids"].tolist() == ids and np.array_equal(gold, p[split + "_gold"])
            if same and model["status"] == "completed":
                predictions[split + "_pred"] = p[split + "_" + key]
        ref = run["fits"]["default"]
        assert ref["train_y_sha256"] == sha(base)
        baseline = f1_score(sy, p["test_default"], average="macro") * 100
        assert abs(baseline - float(item["lr_f1_pct"])) < 1e-9
        assert abs(baseline - 100 * ref["test_f1"]) < 1e-9
    if same is None:
        key = SETTING
        print("New LR", domain, case, flush=True)
        model = fit_lr(tx, labels, vx, vy, sx, sy, k)
        model["train_y_sha256"] = sha(labels)
        for field in ("valid_pred", "test_pred"):
            values = model.pop(field)
            if values is not None:
                predictions[field] = np.array(values, dtype=np.int8)
    assert model["train_y_sha256"] == sha(labels)
    counts = np.bincount(labels[labels >= 0], minlength=k).tolist()
    assert counts == model["counts"]
    if min(counts) == 0:
        assert model["status"] == "skipped_missing_class"
        pct = delta = None
        classes = 0
    else:
        assert model["status"] == "completed"
        assert model["selected_c"] == max(model["tuning"], key=lambda r: r["selection_score"])["C"]
        for split, gold in (("valid", vy), ("test", sy)):
            pred = predictions[split + "_pred"]
            assert abs(f1_score(gold, pred, average="macro") - model[split + "_f1"]) < 1e-12
            assert abs(float((gold == pred).mean()) - model[split + "_accuracy"]) < 1e-12
        pct = 100 * f1_score(sy, predictions["test_pred"], average="macro")
        delta = pct - float(item["lr_f1_pct"])
        classes = len(np.unique(predictions["test_pred"]))
    row = dict(epsilon=EPS, domain=domain, case=case, source=src, macro_f1_pct=pct,
               delta_pp=delta, fit_key=key, train_labels_changed=int(np.count_nonzero(base != labels)),
               prediction_classes=classes)
    out = HERE / "extra_results" / domain / case
    out.mkdir(exist_ok=True, parents=True)
    np.savez_compressed(out / "predictions.npz", train_ids=np.array(ti), train_y=labels,
                        valid_ids=np.array(vi), valid_gold=vy, test_ids=np.array(si), test_gold=sy,
                        **predictions)
    gr.write_json(out / "metrics.json", dict(**row, dataset=data, matched_setting=same, k=k,
                  inputs=run["inputs"], setup=run["setup"], fit=model))
    print(domain, case, key, pct, row["train_labels_changed"], flush=True)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    panel = [r for r in gr.rows(DATA.parent / "beta_gamma_analyze/base7/by_case.csv")
             if (float(r["beta"]), float(r["gamma"])) == (.25, .05)]
    assert len(panel) == 17 and len({r["source"] for r in panel}) == 12
    assert all(len({r["case"] for r in panel if r["domain"] == d}) == n
               for d, n in (("source", 7), ("transfer", 10)))
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        jobs = {r["case"]: pool.submit(score, r) for r in sorted(panel, key=lambda r: r["dataset"] not in ("AGnews", "Yelp"))}
        rows = [jobs[r["case"]].result() for r in panel]
    with (HERE / "extra_scores.csv").open("w", encoding="utf-8-sig", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    for domain in ("source", "transfer"):
        group = [r for r in rows if r["domain"] == domain]
        print(domain, len(group), "new", sum(r["fit_key"] == SETTING for r in group),
              "mean", fmean(r["macro_f1_pct"] for r in group) if all(r["macro_f1_pct"] is not None for r in group) else None)


if __name__ == "__main__":
    main()
