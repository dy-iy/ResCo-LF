"""Check the archived epsilon replay and aggregate the paper's 7+10 panel."""
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from statistics import fmean

import numpy as np
from sklearn.metrics import f1_score
from replay import GRID, SOURCES

HERE = Path(__file__).resolve().parent
DATA = HERE.parent


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save(name, data):
    with (HERE / name).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0])
        writer.writeheader()
        writer.writerows(data)


def check(ok, where):
    if not ok:
        raise ValueError(f"Replay mismatch at {where}")


def decisions(sources):
    rows = []
    for source in sources:
        traces = load(HERE / "replay" / (source + ".json"))["settings"]
        ref = traces["default"]
        for key, eps in GRID.items():
            trace = traces[key]
            check(trace["config"] == dict(T=4, B=5, beta=.25, gamma=.05, epsilon=eps)
                  and len(trace["rounds"]) == 4, (source, key))
            for i, (step, base) in enumerate(zip(trace["rounds"], ref["rounds"]), 1):
                dq = Fraction(step["exact_gain"])
                threshold = Fraction(str(eps))
                check(step["attempt"] == i and float(dq) == step["delta_q"]
                      and step["accepted"] == (dq > threshold), (source, key, i))
                rows.append(dict(epsilon=eps, source=source, attempt=i, delta_q=float(dq),
                                 exact_gain=str(dq), default_delta_q=base["delta_q"],
                                 fixed_gain_accepted=Fraction(base["exact_gain"]) > threshold,
                                 accepted=step["accepted"], default_accepted=base["accepted"],
                                 decision_changed=step["accepted"] != base["accepted"],
                                 parent_changed=step["parent_changed"],
                                 selected_changed=set(step["selected"]) != set(base["selected"]),
                                 selected="|".join(step["selected"]), skipped="|".join(step["skipped"])))
    return rows


def interval(steps, name):
    """First divergence from the reference path is decided on its own parent."""
    rejected = [r for r in steps if not r["accepted"]]
    accepted = [r for r in steps if r["accepted"]]
    gain = lambda r: Fraction(r["exact_gain"])
    lo = max([Fraction(0)] + [gain(r) for r in rejected])
    hi = min(map(gain, accepted))
    check(lo <= Fraction(1, 100) < hi, name)
    check(all((gain(r) > lo) == r["accepted"] for r in steps), name)
    check(any((gain(r) > hi) != r["accepted"] for r in steps), name)
    def binding(rows, value):
        return "|".join(f"{r['source']}/r{r['attempt']}" for r in rows if gain(r) == value)
    return dict(source=name, lower_inclusive=str(lo), upper_exclusive=str(hi),
                lower_decimal=float(lo), upper_decimal=float(hi),
                lower_bound_by=binding(rejected, lo), upper_bound_by=binding(accepted, hi))


def mechanism(attempts, sources):
    reference = [r for r in attempts if r["epsilon"] == GRID["default"]]
    intervals = [interval([r for r in reference if r["source"] == src], src) for src in sources]
    common = interval(reference, "all")
    check(max(Fraction(r["lower_inclusive"]) for r in intervals) == Fraction(common["lower_inclusive"])
          and min(Fraction(r["upper_exclusive"]) for r in intervals) == Fraction(common["upper_exclusive"]),
          "intersection")
    paths, summary = [], []
    for eps in GRID.values():
        steps = [r for r in attempts if r["epsilon"] == eps]
        accepted = sum(r["accepted"] for r in steps)
        changed = sum(r["decision_changed"] for r in steps)
        matches = 0
        for src, bounds in zip(sources, intervals):
            seq = [r for r in steps if r["source"] == src]
            check([r["attempt"] for r in seq] == [1, 2, 3, 4], src)
            def pattern(key):
                return "".join("A" if r[key] else "R" for r in seq)
            identical = pattern("accepted") == pattern("default_accepted")
            check(identical == (Fraction(bounds["lower_inclusive"]) <= Fraction(str(eps))
                                < Fraction(bounds["upper_exclusive"])), (src, eps))
            matches += identical
            paths.append(dict(epsilon=eps, source=src, path=pattern("accepted"),
                              default_path=pattern("default_accepted"), unchanged=identical,
                              fixed_gain_path=pattern("fixed_gain_accepted"),
                              changed_rounds="|".join(str(r["attempt"]) for r in seq if r["decision_changed"])))
        summary.append(dict(epsilon=eps, attempts=len(steps), accepted=accepted,
                            rejected=len(steps)-accepted, acceptance_pct=100*accepted/len(steps),
                            tasks=len(sources), unchanged_tasks=matches, path_agreement_pct=100*matches/len(sources),
                            changed_decisions=changed, matching_decisions=len(steps)-changed,
                            decision_agreement_pct=100*(len(steps)-changed)/len(steps),
                            fixed_gain_accepted=sum(r["fixed_gain_accepted"] for r in steps)))
    save("rounds.csv", attempts)
    save("paths.csv", paths)
    save("stability.csv", [common, *intervals])
    return summary


def scores(panel):
    rows = []
    for item in panel:
        domain, case, src = item["domain"], item["case"], item["source"]
        loc = DATA / "results" / domain / case
        record = load(loc / "metrics.json")
        check(record["source"] == src, case)
        with np.load(loc / "predictions.npz") as pred, np.load(
                DATA / "weak_labels" / domain / (case + ".npz")) as labels:
            check(np.array_equal(labels["test_ids"], pred["test_ids"]), case)
            for key, eps in GRID.items():
                if key == "epsilon_0.05":
                    continue
                fit_key = record["settings"][key]["fit"]
                fit = record["fits"][fit_key]
                train = labels["train_" + key]
                check(fit["status"] == "completed" and min(fit["counts"]) > 0
                      and fit["train_y_sha256"] == sha256(train.tobytes()).hexdigest()
                      and np.array_equal(train, labels["train_" + fit_key]), (case, key))
                test = pred["test_" + fit_key]
                score = 100 * f1_score(pred["test_gold"], test, average="macro")
                delta = score - float(item["lr_f1_pct"])
                check(abs(score - 100 * fit["test_f1"]) < 1e-9
                      and (key != "default" or abs(delta) < 1e-9), (case, key))
                rows.append(dict(epsilon=eps, domain=domain, case=case, source=src,
                                 macro_f1_pct=score, delta_pp=delta, fit_key=fit_key,
                                 train_labels_changed=int(np.count_nonzero(train != labels["train_default"])),
                                 prediction_classes=len(np.unique(test))))
    extra = read(HERE / "extra_scores.csv")
    check(len(extra) == len(panel) and {(r["domain"], r["source"], r["case"]) for r in extra} ==
          {(r["domain"], r["source"], r["case"]) for r in panel}, "new cases")
    for r in extra:
        for field in ("epsilon", "macro_f1_pct", "delta_pp"):
            r[field] = float(r[field])
        check(r["epsilon"] == .05, r["case"])
        baseline = next(x for x in panel if (x["domain"], x["case"]) == (r["domain"], r["case"]))
        check(abs(r["macro_f1_pct"] - float(baseline["lr_f1_pct"]) - r["delta_pp"]) < 1e-9, r["case"])
    return rows + extra


def main():
    panel = [r for r in read(DATA.parent / "beta_gamma_analyze/base7/by_case.csv")
             if (float(r["beta"]), float(r["gamma"])) == (.25, .05)]
    sources = list(dict.fromkeys(r["source"] for r in panel))
    check(len(sources) == 12 and len(panel) == 17 and all(
        len({r["case"] for r in panel if r["domain"] == domain}) == n
        for domain, n in (("source", 7), ("transfer", 10))), "panel")
    check(set(sources) == set(SOURCES), "sources")
    summary = mechanism(decisions(sources), sources)
    save("mechanism.csv", summary)
    if not (HERE / "extra_scores.csv").is_file():
        print("Decision analysis complete. Run score_extra.py before aggregating downstream scores.")
        return
    results = scores(panel)
    for row in summary:
        eps = row["epsilon"]
        for domain in ("source", "transfer"):
            items = [r for r in results if r["epsilon"] == eps and r["domain"] == domain]
            row[domain + "_n"] = len(items)
            row[domain + "_lr_pct"] = fmean(r["macro_f1_pct"] for r in items)
            row[domain + "_delta_pp"] = fmean(r["delta_pp"] for r in items)
        print(eps, row["accepted"], row["source_lr_pct"], row["transfer_lr_pct"])
    save("summary.csv", summary)
    save("by_case.csv", results)


if __name__ == "__main__":
    main()
