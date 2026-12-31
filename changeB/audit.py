"""Audit four attempts at each LF edit cap. Read-only with --partial.

The B=5 control is the first four archived attempts, including any rejections.
Its recorded calls are historical. Only calls in the other arms are new.
"""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from statistics import fmean
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
sys.path.insert(0, str(REPO / "benchmark"))
from core.ast_ops import validate_changes

BASE = ("SMS", "YouTube", "IMDb", "Yelp", "AGnews", "EDOS", "Youtube_Collusion_Scam")
EXTRA = ("sentube_en", "rotten_tomatoes", "tripadvisor", "huffpost_4", "cmsb_en")
NAMES = BASE + EXTRA
CAPS = (1, 3, 5, 7, 9)
CONTROL = 5
ATTEMPTS = 4
MODEL = "deepseek-v4-pro"
SYNTH, SURGEON, REPAIR = "CoverageSynthesizer", "PrecisionSurgeon", "MicroRepair"


def check(ok, item):
    if not ok:
        raise ValueError(f"B audit failed: {item}")


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def archive(name):
    return REPO / ("benchmark" if name in BASE else "more_data_benchmark") / name


def quality(metrics):
    confusion = metrics["valid"]["confusion"]
    return sum(Fraction(row[k] - sum(row[j] for j in confusion if j != k), sum(row.values()))
               for k, row in confusion.items()) / len(confusion)


def check_start(folder, base):
    first = Path("versions/v2/results")
    ref = base / first / "specialist_candidates.json"
    meta = read(folder / first / "shared.json")
    check(meta["sha256"] == digest(ref) == digest(folder / first / ref.name)
          and meta["source"].replace("\\", "/") == ref.relative_to(REPO).as_posix()
          and meta["original_run"] == read(base / first / "decision.json")["run_id"]
          and meta["initial_rules_sha256"] == digest(base / "versions/v1/lfs.py")
          == digest(folder / "versions/v1/lfs.py"), folder / first)
    evidence = first / "distilled_evidence.json"
    check(read(folder / evidence) == read(base / evidence), folder / evidence)


def check_objective(report, metrics, q, control, path):
    conflict = metrics["train"]["conflict_rate"]
    check(abs(report["train_conflict"] - conflict) <= 5.01e-6
          and abs(report["compiled_q"] - q) <= 5.01e-7, path)
    # Historical reports did not log beta/gamma. Some used the fold average
    # as half of the quality term. Keep both formulas distinct in the audit.
    if not control:
        check((report["beta_std"], report["gamma_conflict"]) == (0.25, 0.05), path)
    penalty = .25 * report["fold_std"] + .05 * conflict
    modern = abs(report["compiled_obj"] - (q - penalty)) <= 6.26e-7
    old = abs(report["compiled_obj"] - ((q + report["fold_mean"]) / 2 - penalty)) <= 8.76e-7
    check(modern or (control and old), path)
    if control and old:
        return "indistinguishable" if modern else "historical_mean"
    return "Q"


def check_edits(cap, parent, candidate, report, decision):
    """Compare the final subset to the actual function-level diff, including pruning."""
    res = candidate / "results"
    if cap != CONTROL:
        check((report["max_lf_changes"], report["max_add_candidates"], report["max_surgeon_targets"])
              == (cap, 5, 3), res / "compile_report.json")
    candidates = report["candidates"]
    selected = [c for c in candidates if c["selected"]]
    check(len(candidates) == decision["compiled_candidates_valid"] == report["n_raw_valid"]
          and sum(c["overfit_rejected"] for c in candidates)
          == decision["compiled_overfit_filtered"] == report["n_overfit_filtered"]
          and len(report["invalid_candidates"]) == report["n_raw_invalid"]
          and 0 < len(selected) == decision["compiled_selected"] == report["n_selected"] <= cap
          and not any(c["overfit_rejected"] for c in selected), res / "compile_report.json")
    ops = {(c["action"], c["target"], c["source_agent"]) for c in selected}
    for items in (report["selected_operations"], read(res / "analysis.json")["operations"]):
        check(len(items) == len(selected) == len(ops)
              and ops == {(c["action"], c["target"], c["source_agent"]) for c in items}, res)
    diff = validate_changes((parent / "lfs.py").read_text(encoding="utf-8-sig"),
                            (candidate / "lfs.py").read_text(encoding="utf-8-sig"), cap)
    actual = {(c["action"], c["target"]) for c in diff}
    check(actual <= {(a, t) for a, t, _ in ops}, candidate / "lfs.py")
    trace = report["selection_trace"]
    greedy = sum(x["event"] == "select" for x in trace)
    fallback = sum(x["event"] == "fallback_best_single" for x in trace)
    pruned = sum(x["event"] == "prune_redundant" for x in trace)
    check(greedy <= cap and greedy + fallback - pruned == len(selected), res)
    return dict(selected=len(selected), edits=len(diff), accepted_edits=len(diff) if decision["accepted"] else 0,
                greedy_selected=greedy, pruned=pruned, fallback=fallback, greedy_at_cap=greedy == cap,
                selected_at_cap=len(selected) == cap, at_cap=len(diff) == cap,
                accepted_at_cap=decision["accepted"] and len(diff) == cap,
                eligible_targets=len({x["target"] for x in candidates if not x["overfit_rejected"]}),
                **{kind: sum(x["action"] == kind for x in diff) for kind in ("add", "modify", "delete")})


def check_generation(res, shared, decision, evidence, pool, calls):
    targets = evidence["surgeon_targets"]
    generated = pool["candidates"]
    counts = Counter(c["source_agent"] for c in generated)
    check(len(targets) <= 3 and counts[SYNTH] <= 5 and set(counts) <= {SYNTH, SURGEON}
          and all(c["action"] == "add" for c in generated if c["source_agent"] == SYNTH)
          and all(c["target"] in targets for c in generated if c["source_agent"] == SURGEON), res)
    expected = set() if shared else {SYNTH}
    if evidence["trigger_surgeon"] and not shared:
        expected.add(SURGEON)
    if decision["micro_repair_used"]:
        expected.add(REPAIR)
    stages = Counter(t["阶段"] for t in calls)
    check(all(s in expected or (s.endswith(" 修复") and s[:-3] in expected) for s in stages)
          and all(n == 1 for n in stages.values()), res / "decision.json")
    # Incoming replies without usage are not recorded by the original API client.
    # Report those as missing rather than counting them as zero-token calls.
    missing = sorted(expected - set(stages))
    errors = res / "errors.json"
    for stage, stem in ((SYNTH, "coverage_synthesizer"), (SURGEON, "precision_surgeon"),
                        (REPAIR, "micro_repair")):
        if stage in expected:
            check(any(res.glob(stem + "*_raw.txt")) or errors.is_file()
                  or any(e["agent"] == stage for e in pool["errors"]), res / stem)
    return dict(candidates=len(generated), generated=counts[SYNTH], surgeon_targets=len(targets),
                surgeon_candidates=counts[SURGEON], micro_repair=decision["micro_repair_used"],
                agent_errors=len(pool["errors"]), error_log=errors.is_file(),
                missing_usage="|".join(missing), calls=len(calls), tokens=sum(int(t["总Token"]) for t in calls),
                stages="|".join(sorted(stages)))


def verify_branch(cap, name, folder, through=ATTEMPTS):
    check(1 <= through <= ATTEMPTS, through)
    base = archive(name)
    control = cap == CONTROL
    if not control:
        check_start(folder, base)
    versions = folder / "versions"
    split = read(base / "versions/v1/simple_vote/metrics.json")["data_split"]
    metrics = read(versions / "v1/simple_vote/metrics.json")
    check(metrics["data_split"] == split, versions / "v1")
    current = "v1"
    tokens = rows(folder / "tokens.csv") if (folder / "tokens.csv").is_file() else []
    logs = []
    for attempt in range(1, through + 1):
        version = f"v{attempt + 1}"
        path = versions / version
        res = path / "results"
        d = read(res / "decision.json")
        cfg = read(base / "versions/v2/results/decision.json")["config"]
        if not control:
            cfg.update(max_lf_changes=cap, rejection_patience=ATTEMPTS)
        old = quality(metrics)
        proposal = read(path / "simple_vote/metrics.json")
        new = quality(proposal)
        check(proposal["data_split"] == split and proposal["lf_version"] == version
              and d["config"] == cfg and cfg["max_lf_changes"] == cap
              and d["round"] == attempt and d["parent_version"] == current and d["candidate_version"] == version
              and d["method"] == "ResCo-LF" and d["aggregator"] == "simple_vote" and d["split"] == "valid"
              and d["alpha"] == 1 and d["epsilon"] == cfg["acceptance_epsilon"] == .01
              and d["accepted"] is (new - old > Fraction(str(d["epsilon"])))
              and d["parent_q"] == float(old) and d["candidate_q"] == float(new)
              and d["delta_q"] == float(new - old), res / "decision.json")
        report = read(res / "compile_report.json")
        check(report["passes_gate"] == d["accepted"] and abs(report["delta_q"] - d["delta_q"]) <= 5.01e-7, res)
        formula = check_objective(report, proposal, float(new), control, res / "compile_report.json")
        edits = check_edits(cap, versions / current, path, report, d)
        evidence = read(res / "distilled_evidence.json")
        check(abs(evidence["parent_q"] - float(old)) <= 6e-6, res / "distilled_evidence.json")
        payload = {k: evidence[k] for k in ("trigger_surgeon", "synthesizer_payload", "surgeon_payload")}
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True).encode()
        pool_path = res / "specialist_candidates.json"
        pool = read(pool_path)
        # A repaired candidate may be invalid or deduplicated. It cannot
        # increase the number of distinct editable targets in the pool.
        proposed = {(x["action"], x["target"]) for x in pool["candidates"]}
        compiled = report["candidates"] + report["invalid_candidates"]
        check(all((c["action"], c["target"]) in proposed for c in compiled)
              and sum(c["source_agent"] == REPAIR for c in compiled) <= int(d["micro_repair_used"]), res)
        calls = [t for t in tokens if t["版本"] == version and t["运行批次"] == d["run_id"]]
        origin = "archive" if control else ("shared" if attempt == 1 else "live")
        generation = check_generation(res, origin == "shared", d, evidence, pool, calls)
        logs.append(dict(B=cap, dataset=name, round=attempt, parent=current, candidate=version,
                         accepted=d["accepted"], delta_q=d["delta_q"], **edits, **generation,
                         invalid=report["n_raw_invalid"], filtered=report["n_overfit_filtered"],
                         origin=origin, run_id=d["run_id"], objective_base=formula,
                         evidence_sha256=sha256(canonical).hexdigest(), pool_sha256=digest(pool_path),
                         lf_sha256=digest(path / "lfs.py")))
        if d["accepted"]:
            metrics, current = proposal, version
    if not control and through == ATTEMPTS:
        retained = read(folder / "retained.json")
        expected = dict(dataset=name, version=current, attempts=ATTEMPTS, accepted=sum(r["accepted"] for r in logs),
                        model=MODEL, max_lf_changes=cap)
        check(all(retained[k] == v for k, v in expected.items()), folder / "retained.json")
    # Keep usage from interrupted and retried runs separate. The historical
    # control can have later attempts which must not enter the four-round cost.
    keys = {(r["candidate"], r["run_id"]) for r in logs}
    other = [] if control else [t for t in tokens if int(t["版本"][1:]) <= through + 1
                                and (t["版本"], t["运行批次"]) not in keys]
    return logs, current, other


def summarize(logs, other):
    def total(key):
        return sum(r[key] for r in logs)

    return dict(completed=sum(r["round"] == ATTEMPTS for r in logs), rounds=len(logs), accepted=total("accepted"),
                selected=total("selected"), edits=total("edits"), accepted_edits=total("accepted_edits"),
                mean_edits=fmean(r["edits"] for r in logs) if logs else None,
                greedy_at_cap=total("greedy_at_cap"), selected_at_cap=total("selected_at_cap"),
                at_cap=total("at_cap"), accepted_at_cap=total("accepted_at_cap"),
                edits_histogram=Counter(r["edits"] for r in logs),
                eligible_at_least_cap=sum(r["eligible_targets"] >= r["B"] for r in logs),
                pruned=total("pruned"), fallback=total("fallback"), micro_repairs=total("micro_repair"),
                calls=total("calls"), tokens=total("tokens"), interrupted_calls=len(other),
                interrupted_tokens=sum(int(t["总Token"]) for t in other),
                stages=Counter(s for r in logs for s in r["stages"].split("|") if s),
                agent_errors=total("agent_errors"), rounds_with_error_log=total("error_log"),
                missing_usage=[f'{r["dataset"]}/{r["candidate"]}/{r["missing_usage"]}'
                               for r in logs if r["missing_usage"]],
                objective_base=Counter(r["objective_base"] for r in logs))


def verify_results(retained):
    """Cross-check links to the retained versions and paired means after LR scoring."""
    details = rows(ROOT / "by_case.csv")
    summary = rows(ROOT / "summary.csv")
    check(len(details) == 17 * len(CAPS) and len(summary) == len(CAPS)
          and {int(r["B"]) for r in summary} == set(CAPS), "result row counts")
    scores, skipped = {}, []
    for row in details:
        cap, domain, case = int(row["B"]), row["domain"], row["case"]
        path = ROOT / row["metrics"]
        result = read(path)
        version, accepted = retained[cap, row["source"]]
        group = scores.setdefault((cap, domain), {})
        check(case not in group and row["source_version"] == version and int(row["accepted"]) == accepted
              and row["status"] == result.get("status", "completed"), path)
        if row["status"] == "completed":
            score = 100 * result["test"]["macro_f1"]
            check(abs(score - float(row["lr_f1_pct"])) < 1e-9
                  and abs(100 * result["test"]["accuracy"] - float(row["accuracy_pct"])) < 1e-9, path)
            group[case] = score
        else:
            check(row["status"] == "skipped_single_class" and not row["lr_f1_pct"] and not row["accuracy_pct"], path)
            group[case] = None
            skipped.append(dict(B=cap, domain=domain, case=case, reason=row["reason"]))
    for domain, size in (("source", 7), ("transfer", 10)):
        ref = scores[CONTROL, domain]
        check(len(ref) == size and (domain != "source" or set(ref) == set(BASE)), domain)
        common = {k for k in ref if all(scores[b, domain][k] is not None for b in CAPS)}
        for row in summary:
            group = scores[int(row["B"]), domain]
            n = sum(x is not None for x in group.values())
            avg = row[domain + "_lr_pct"]
            check(group.keys() == ref.keys() and int(row[domain + "_n"]) == n
                  and int(row[domain + "_common_n"]) == len(common)
                  and (abs(float(avg) - fmean(group.values())) < 1e-9 if n == size else not avg), row)
            if common:
                check(abs(float(row[domain + "_common_pct"]) - fmean(group[k] for k in common)) < 1e-9
                      and abs(float(row[domain + "_delta_pp"]) - fmean(group[k] - ref[k] for k in common)) < 1e-9, row)
    return dict(rows_checked=len(details), completed=len(details) - len(skipped), skipped=skipped)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--partial", action="store_true", help="check all completed decisions without writing")
    args = parser.parse_args()
    records, by_cap, retained = [], {}, {}
    for cap in CAPS:
        logs, extra = [], []
        config = ROOT / f"B{cap}" / "config.json"
        if cap != CONTROL and (not args.partial or config.is_file()):
            expected = dict(max_lf_changes=cap, max_add_candidates=5, max_surgeon_targets=3,
                            beta_std=.25, gamma_conflict=.05, rounds=ATTEMPTS, model=MODEL,
                            shared="versions/v2/results/specialist_candidates.json",
                            live_expert_rounds=[2, 3, 4], allow_micro_repair=True)
            check(read(config) == expected, config)
        for name in NAMES:
            folder = archive(name) if cap == CONTROL else ROOT / f"B{cap}" / name
            through = ATTEMPTS
            if args.partial and cap != CONTROL and not (folder / "retained.json").is_file():
                through = sum((folder / f"versions/v{i+2}/results/decision.json").is_file()
                              for i in range(ATTEMPTS))
                if through == 0 or through == ATTEMPTS:
                    continue  # no completed decision or waiting for retained.json
            branch, version, unused = verify_branch(cap, name, folder, through=through)
            retained[cap, name] = version, sum(r["accepted"] for r in branch)
            logs.extend(branch)
            extra.extend(unused)
        records.extend(logs)
        by_cap[str(cap)] = summarize(logs, extra)
    new = [r for r in records if r["B"] != CONTROL]
    summary = dict(completed=sum(r["round"] == ATTEMPTS for r in new), rounds=len(new),
                   shared=sum(r["origin"] == "shared" for r in new),
                   live=sum(r["origin"] == "live" for r in new),
                   calls=sum(r["calls"] for r in new), tokens=sum(r["tokens"] for r in new),
                   interrupted_calls=sum(s["interrupted_calls"] for s in by_cap.values()),
                   interrupted_tokens=sum(s["interrupted_tokens"] for s in by_cap.values()),
                   control={n: retained[CONTROL, n][0] for n in NAMES}, by_B=by_cap)
    summary["all_recorded_calls"] = summary["calls"] + summary["interrupted_calls"]
    summary["all_recorded_tokens"] = summary["tokens"] + summary["interrupted_tokens"]
    if not args.partial:
        check(len(records) == len(CAPS) * len(NAMES) * ATTEMPTS, "incomplete branches")
        summary["scores"] = (verify_results(retained) if (ROOT / "summary.csv").is_file()
                             and (ROOT / "by_case.csv").is_file() else "not checked, score tables unavailable")
        with (ROOT / "rounds.csv").open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=records[0])
            writer.writeheader()
            writer.writerows(records)
        (ROOT / "audit.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
