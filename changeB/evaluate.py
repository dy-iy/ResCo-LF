"""Evaluate completed four-attempt B runs using simple vote and TF-IDF + LR.

The B=5 control and its predictions are always read-only. Training is local,
restricted to new B folders. Only complete 7+10 panels appear in summary.csv.
"""
import argparse
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
import csv
from fractions import Fraction
import os
from pathlib import Path
from statistics import fmean
import sys
from tempfile import TemporaryDirectory
import time

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from beta_gamma_analyze import live_lr as lr
from beta_gamma_analyze.base7 import summarize as previous
from more_data_benchmark.datasets import FILES, TASKS, digest, read_json

BUDGETS = (1, 3, 5, 7, 9)
DEFAULT = 5
BASE = previous.BASE
TARGET = {lr.transfer.DIRECTIONS[k][1]: k for k in lr.CASES}
SOURCES = tuple(dict.fromkeys((*BASE, *TARGET)))
PANELS = {"source": BASE, "transfer": lr.CASES}
METRICS = Path(lr.AGG) / "tfidf_lr_results" / "metrics.json"
check = previous.check


def archive(name):
    return ROOT / ("more_data_benchmark" if name in TASKS else "benchmark") / name


def folder(b, name):
    return archive(name) if b == DEFAULT else HERE / f"B{b}" / name


def check_split(name):
    data = ROOT / "data" / name
    split = TASKS[name] if name in TASKS else read_json(data / "split.json")
    files = FILES if name in TASKS else split.get("csv_filenames", {})
    for part, expected in split["csv_sha256"].items():
        path = data / files.get(part, part + ".csv")
        check(digest(path) == expected, path)


def quality(version, expected_split):
    m = read_json(version / lr.AGG / "metrics.json")
    check(m["data_split"] == expected_split and m["lf_version"] == version.name
          and m["aggregator"] == lr.AGG, version)
    c = m["valid"]["confusion"]
    return sum(Fraction(row[y] - sum(row[z] for z in c if z != y), sum(row.values()))
               for y, row in c.items()) / len(c)


def retained(b, name):
    """Follow every decision including rejections. Do not select on test scores."""
    home = folder(b, name)
    original = archive(name)
    versions = home / "versions"
    if b != DEFAULT:
        check(home.resolve().is_relative_to(HERE), home)
        for rel in ("versions/v1/lfs.py", "versions/v2/results/specialist_candidates.json"):
            check(digest(home / rel) == digest(original / rel), home / rel)
    ref = read_json(original / "versions/v1/simple_vote/metrics.json")["data_split"]
    current = versions / "v1"
    q = quality(current, ref)
    accepted = 0
    for i in range(2, 6):
        candidate = versions / f"v{i}"
        rel = f"versions/v{i}/results/decision.json"
        d = read_json(home / rel)
        cfg = read_json(original / rel)["config"]
        if b != DEFAULT:
            cfg.update(max_lf_changes=b, rejection_patience=max(4, cfg["rejection_patience"]))
        new_q = quality(candidate, ref)
        check(d["config"] == cfg and cfg["max_lf_changes"] == b and cfg["acceptance_epsilon"] == .01
              and d["round"] == i - 1 and d["parent_version"] == current.name
              and d["candidate_version"] == candidate.name and d["aggregator"] == lr.AGG
              and d["split"] == "valid" and d["epsilon"] == .01
              and d["accepted"] is (new_q - q > Fraction(1, 100))
              and abs(d["delta_q"] - float(new_q - q)) < 1e-10, home / rel)
        if d["accepted"]:
            current, q = candidate, new_q
            accepted += 1
    if b != DEFAULT:
        record = read_json(home / "retained.json")
        check(record["dataset"] == name and record["version"] == current.name
              and record["attempts"] == 4 and record["accepted"] == accepted
              and record["max_lf_changes"] == b, home / "retained.json")
    return current, accepted


def result_row(b, source, version, accepted, direction, metrics, result):
    status = result.get("status", "completed")
    if status == "completed":
        check((metrics.parent / "valid_predictions.csv").is_file(), metrics)
        f1, acc = 100 * result["test"]["macro_f1"], 100 * result["test"]["accuracy"]
        c = result["config"]["logistic_regression"]["C"]
    else:
        check(status == "skipped_single_class" and result.get("reason"), metrics)
        f1 = acc = c = None
    dataset = lr.transfer.DIRECTIONS[direction][2] if direction else source
    return dict(B=b, domain="transfer" if direction else "source", source=source,
                dataset=dataset, case=direction or source, status=status,
                lr_f1_pct=f1, accuracy_pct=acc, C=c, train_size=result["train"]["used"],
                source_version=version.name, accepted=accepted,
                origin="archive_4" if b == DEFAULT else "live_4",
                metrics=Path(os.path.relpath(metrics, HERE)).as_posix(), reason=result.get("reason", ""))


def evaluate(b, name, allow_fit=False, vote_jobs=1):
    """Each process owns one source and at most one frozen transfer at a time."""
    version, accepted = retained(b, name)
    train = allow_fit and b != DEFAULT
    rows = []
    if name in BASE:
        path = version / METRICS
        if train:
            check(path.resolve().is_relative_to(HERE / f"B{b}"), path)
        result = lr.source_lr(version, train=train)
        rows.append(result_row(b, name, version, accepted, None, path, result))
    if name in TARGET:
        direction = TARGET[name]
        if b == DEFAULT:
            arm, _, target = lr.paths(lr.DEFAULT, direction)
        else:
            arm = f"B{b}"
            target = HERE / arm / "transfer" / lr.transfer.DIRECTIONS[direction][0] / direction
        path = target / "versions/v1" / METRICS
        with lr.simple_vote_only(train):
            if train and not path.exists():
                check(target.resolve().is_relative_to(HERE / arm)
                      and path.resolve().is_relative_to(HERE / arm), target)
                lr.transfer.run_direction(arm, direction, version, target, jobs=vote_jobs)
            # Validates target split hashes, frozen script, labels, and LR inputs.
            lr.transfer.inspect(arm, direction, version, target)
        rows.append(result_row(b, name, version, accepted, direction, path, read_json(path)))
    return rows


def verify(rows, gold):
    for row in rows:
        if row["status"] == "completed":
            # The shared verifier resolves relative paths against the beta/gamma study.
            previous.check_score(dict(row, metrics=str((HERE / row["metrics"]).resolve())), gold)


def control(gold):
    """Re-use exactly the 17 archived center-cell results, checking their provenance."""
    source = previous.OUT / "by_case.csv"
    original = [r for r in previous.read_csv(source) if previous.key(r) == lr.DEFAULT]
    refs = {(r["domain"], r["case"]): r for r in original}
    check(len(refs) == len(original) == 17, source)
    results = {}
    for name in SOURCES:
        check_split(name)
        rows = evaluate(DEFAULT, name)
        for row in rows:
            ref = refs[row["domain"], row["case"]]
            check((HERE / row["metrics"]).resolve() == (previous.OUT / ref["metrics"]).resolve()
                  and all(str(row[k]) == ref[k] for k in ("status", "source", "dataset",
                                                          "source_version", "accepted", "origin", "train_size"))
                  and all(abs(row[k] - float(ref[k])) < 1e-9 for k in ("lr_f1_pct", "accuracy_pct", "C")),
                  ref["metrics"])
            for k in ("lr_f1_pct", "accuracy_pct", "C"):
                row[k] = float(ref[k])
        verify(rows, gold)
        results[DEFAULT, name] = rows
    return results


def tables(results):
    index = {(b, row["domain"], row["case"]): row
             for (b, name), rows in results.items() for row in rows}
    details = [index[b, domain, case] for b in BUDGETS for domain, cases in PANELS.items()
               for case in cases if (b, domain, case) in index]
    complete = [b for b in BUDGETS if all((b, s) in results for s in SOURCES)]
    summary = {b: dict(B=b) for b in complete}
    for domain, cases in PANELS.items():
        marks = {b: {k: index[b, domain, k]["lr_f1_pct"] for k in cases} for b in complete}
        shared = [k for k in cases if all(marks[b][k] is not None for b in complete)]
        for b, row in summary.items():
            observed = [x for x in marks[b].values() if x is not None]
            row[domain + "_lr_pct"] = fmean(observed) if len(observed) == len(cases) else None
            row[domain + "_n"] = len(observed)
            row[domain + "_common_pct"] = fmean(marks[b][k] for k in shared) if shared else None
            row[domain + "_common_n"] = len(shared)
            row[domain + "_delta_pp"] = (fmean(marks[b][k] - marks[DEFAULT][k] for k in shared)
                                          if shared else None)
    return details, list(summary.values())


def publish(results):
    details, summary = tables(results)
    for filename, rows in (("by_case.csv", details), ("summary.csv", summary)):
        path = HERE / filename
        temp = path.with_suffix(".writing")
        try:
            with temp.open("w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=rows[0])
                writer.writeheader()
                writer.writerows(rows)
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)
    print(f"LR: {len(details)}/85 cases, {len(summary)}/5 complete budgets", flush=True)


def prepare_transfers(vote_jobs):
    """Precompute slow targets without replacing results or writing tables.

    Temporary siblings preserve the relative source paths in config.json.
    Publish each directory only after scoring and verifying the frozen LF set.
    """
    priority = ("huffpost_4", "rotten_tomatoes", "tripadvisor", "Yelp", "IMDb", "AGnews")
    ordered = tuple(dict.fromkeys((*priority, *TARGET)))
    for b in (9, 7, 3, 1):
        for name in ordered:
            if not (folder(b, name) / "retained.json").is_file():
                continue
            key = TARGET[name]
            arm = f"B{b}"
            dest = HERE / arm / "transfer" / lr.transfer.DIRECTIONS[key][0] / key
            check(dest.resolve().is_relative_to(HERE / arm), dest)
            if dest.exists():
                continue
            version, _ = retained(b, name)
            dest.parent.mkdir(parents=True, exist_ok=True)
            print(f"Preparing {arm} {key}", flush=True)
            with TemporaryDirectory(dir=dest.parent, prefix="votes_") as tmp, lr.simple_vote_only(True):
                staging = Path(tmp)
                lr.transfer.run_direction(arm, key, version, staging, jobs=vote_jobs)
                lr.transfer.inspect(arm, key, version, staging)
                if dest.exists():
                    continue
                try:
                    staging.rename(dest)
                except OSError:
                    if dest.exists():
                        continue
                    raise
                print(f"Ready {arm} {key}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=2, help="concurrent datasets")
    parser.add_argument("--vote-jobs", type=int, default=1, help="voting workers per transfer")
    parser.add_argument("--watch", type=int, default=0, help="poll every N seconds until all retained runs finish")
    parser.add_argument("--only-report", action="store_true", help="verify and summarize existing LR outputs only")
    parser.add_argument("--strict", action="store_true", help="require all 85 cases, including documented skips")
    parser.add_argument("--prepare-transfers", action="store_true",
                        help="Precompute remaining transfers locally, without touching summary tables")
    args = parser.parse_args()
    if min(args.jobs, args.vote_jobs) <= 0 or args.watch < 0 or (args.only_report and args.watch):
        parser.error("Use positive job counts and nonnegative polling. --only-report excludes --watch.")
    if args.prepare_transfers:
        if args.only_report or args.watch or args.strict:
            parser.error("Run --prepare-transfers separately from evaluation and reporting")
        return prepare_transfers(args.vote_jobs)
    gold = {}
    results = control(gold)
    todo = {(b, name) for b in BUDGETS if b != DEFAULT for name in SOURCES}
    failed, running = set(), {}
    publish(results)
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        while todo or running:
            for b, name in sorted(todo):
                if (folder(b, name) / "retained.json").is_file():
                    task = pool.submit(evaluate, b, name, not args.only_report, args.vote_jobs)
                    running[task] = (b, name)
                    todo.remove((b, name))
            if not args.watch and not running:
                break
            if not running:
                time.sleep(args.watch)
                continue
            done, _ = wait(running, timeout=args.watch or None, return_when=FIRST_COMPLETED)
            for task in done:
                k = running.pop(task)
                try:
                    rows = task.result()
                    verify(rows, gold)
                except Exception as exc:
                    failed.add(k)
                    print(f"ERROR {k} {type(exc).__name__} {exc}", file=sys.stderr, flush=True)
                else:
                    results[k] = rows
                    print(f"Verified {k}", flush=True)
                    publish(results)
    if failed or (args.strict and todo):
        raise SystemExit(f"Failed: {sorted(failed)}; missing: {sorted(todo)}")


if __name__ == "__main__":
    main()
