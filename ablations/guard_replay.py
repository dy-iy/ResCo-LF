"""Offline counterfactuals for the two archived four-attempt runs. No LLM requests."""
from __future__ import annotations

import argparse
import ast
from concurrent.futures import ProcessPoolExecutor, as_completed
import csv
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path
import random
from statistics import fmean
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from benchmark.core.ast_ops import read_lfs_ast, strip_code_fence, validate_single_candidate
from more_data_benchmark.datasets import TASKS, read_json, write_json
from ablations.iterate import DATASETS

ARMS = ("full", "no_overfit_guard")
PAIRS = {"SMS": ["YouTube"], "YouTube": ["SMS"]}
for new, spec in TASKS.items():
    old = spec["reverse_target"]
    PAIRS[new] = [old]
    PAIRS.setdefault(old, []).append(new)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def split(name, part):
    data = ROOT / "data" / name
    if name in TASKS:
        file = "train_unlabeled.csv" if part == "train" else part + ".csv"
        labels = TASKS[name]["labels"]
    else:
        meta = read_json(data / "split.json")
        file = meta.get("csv_filenames", {}).get(part, part + ".csv")
        labels = meta.get("label_mapping", {"ham": "ham", "spam": "spam"})
    ids = {x: i for i, pair in enumerate(labels.items()) for x in pair}
    index, texts, gold = [], [], []
    for r in rows(data / file):
        index.append(r["id"])
        texts.append(r["text"])
        if part != "train":
            gold.append(ids[r["label"]])
    return index, texts, np.asarray(gold, dtype=np.int8)


def version_dir(arm, src):
    if arm == "full":
        arm = "more_data_benchmark" if src in TASKS else "benchmark"
    return ROOT / arm / src / "versions"


def rules(text):
    names, tree, common = read_lfs_ast(text)
    return {name: ast.unparse(tree[name]) for name in names}, common


def archive(arm, name):
    folder = version_dir(arm, name)
    start = (folder / "v1/lfs.py").read_text(encoding="utf-8-sig")
    first, header = rules(start)
    state, parent, rounds = first, "v1", []
    for idx in range(2, 6):
        p = folder / f"v{idx}"
        res = p / "results"
        d = read_json(res / "decision.json")
        cr = read_json(res / "compile_report.json")
        assert d["parent_version"] == parent and d["config"]["enable_overfit_guard"] == (arm == "full")
        current = (folder / parent / "lfs.py").read_text(encoding="utf-8-sig")
        proposal, h = rules((p / "lfs.py").read_text(encoding="utf-8-sig"))
        assert h == header
        raw = read_json(res / "specialist_candidates.json")["candidates"]
        pool = []
        for item in cr["candidates"]:
            action, target = item["action"], item["target"]
            if item["source_agent"] == "MicroRepair":
                reply = (res / "micro_repair_raw.txt").read_text(encoding="utf-8-sig")
                code = json.loads(strip_code_fence(reply))["code"]
            else:
                r = raw[int(item["candidate_id"].split(":")[-1])]
                assert (r["action"], r["target"]) == (action, target)
                code = r.get("code")
            norm, err = validate_single_candidate(current, action, target, code)
            if err:
                raise ValueError((res, target, err))
            item["code"] = ast.unparse(ast.parse(norm)) if action != "delete" else None
            if item["selected"]:
                assert item["code"] == proposal.get(target)
            pool.append(item)
        rounds.append(dict(parent=state, pool=pool, proposal=proposal, decision=d, report=cr))
        if d["accepted"]:
            state, parent = proposal, p.name
    return start, first, rounds, state


def source_columns(folder, versions, train, valid):
    """Reuse evaluated columns even for declined rounds. Check order before pooling."""
    cols = {}
    for i, state in enumerate(versions, 1):
        path = folder / f"v{i}/results/lf_votes.csv"
        matrix = np.empty((len(valid)+len(train), len(state)), dtype=np.int8)
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f)
            assert next(reader)[2:] == list(state)
            counts = dict(train=0, valid=0)
            for part, rid, *values in reader:
                if part not in counts:
                    continue
                ix = counts[part]
                assert (train if part == "train" else valid)[ix] == rid
                matrix[ix + (len(valid) if part == "train" else 0)] = values
                counts[part] += 1
            assert counts == dict(train=len(train), valid=len(valid))
        for code, votes in zip(state.values(), matrix.T):
            if code in cols:
                assert np.array_equal(cols[code], votes)
            else:
                cols[code] = votes.copy()
    return cols


def function(code, base):
    env = base.copy()
    fn = ast.parse(code).body[0]
    exec(compile(code, "<archived candidate>", "exec"), env)
    return env[fn.name]


def cast(code, base, texts):
    return np.fromiter(map(function(code, base), texts), dtype=np.int8, count=len(texts))


def fingerprint(code):
    return hashlib.sha256(code.encode()).hexdigest()


def prepare(arm, name, cache):
    folder = version_dir(arm, name)
    start, initial, rounds, _ = archive(arm, name)
    base = {}
    exec(compile(start, "<trusted v1>", "exec"), base)
    ti, tx, _ = split(name, "train")
    vi, vx, y = split(name, "valid")
    cols = source_columns(folder, [initial, *(r["proposal"] for r in rounds)], ti, vi)
    n = len(y)
    texts = vx + tx
    missing = 0
    for r in rounds:
        for c in r["pool"]:
            code = c["code"]
            if not code:
                continue
            if code not in cols:
                cols[code] = cast(code, base, texts)
                missing += 1
            v = cols[code]
            assert (v[:n] >= 0).sum() == c["valid_hits"] and (v[n:] >= 0).sum() == c["train_hits"]
            assert (v[:n] == y).sum() == c["valid_correct"]
    target_cols = {}
    for dst in PAIRS[name]:
        _, test, _ = split(dst, "test")
        for code in cols:
            target_cols[dst + fingerprint(code)] = cast(code, base, test)
    np.savez_compressed(cache / f"{arm}-{name}.npz",
                        **{fingerprint(k): v for k, v in cols.items()}, **target_cols)
    return dict(arm=arm, name=name, regenerated=missing, columns=len(cols))


def parallel(fn, jobs, cache, datasets=DATASETS):
    out = []
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        fs = {pool.submit(fn, arm, name, cache): (arm, name)
              for name in datasets for arm in ARMS}
        for f in as_completed(fs):
            result = f.result()
            print(fn.__name__, *fs[f], flush=True)
            out.append(result)
    return out


def folds(y, k, seed):
    rng = random.Random(seed)
    splits = [[] for _ in range(5)]
    for i in range(k):
        ix = np.flatnonzero(y == i).tolist()
        assert len(ix) >= 5
        rng.shuffle(ix)
        for j, x in enumerate(ix):
            splits[j % 5].append(x)
    return [np.asarray(sorted(x)) for x in splits]


def majority(columns, state, k, n=None):
    v = np.stack([columns[key][:n] for key in state])
    counts = np.stack([(v == c).sum(axis=0) for c in range(k)])
    p = counts.argmax(axis=0)
    p[(counts == counts.max(axis=0)).sum(axis=0) != 1] = -1
    return p


def q(y, values, k):
    total = np.bincount(y, minlength=k)
    net = np.bincount(y, weights=values, minlength=k)
    return sum(Fraction(int(n), int(t)) for n, t in zip(net, total)) / k


def metrics(y, p, k):
    freq = np.bincount(y, minlength=k) + np.bincount(p[p >= 0], minlength=k)
    tp = np.bincount(y[y == p], minlength=k)
    return dict(f1=float(np.mean(2 * tp / freq)), coverage=float((p >= 0).mean()),
                correct=int(tp.sum()), wrong=int((p >= 0).sum() - tp.sum()))


def gate(c, nv, nt):
    v, t = c["valid_hits"], c["train_hits"]
    return c["action"] == "add" and (
        (v > 0 and t < max(2, min(8, int(round(.0008 * nt)))))
        or (v >= 3 and t < 6 and (t / nt) / (v / nv) < .15) or v == t == 0)


def choose(parent, pool, parts, guard):
    """Match the original strict gain, backward pruning, fallback and outer acceptance."""
    hard, beta, gamma, *legacy = guard
    def score(state):
        value, std, conflict, mean = parts(tuple(sorted(state.values())))
        base = (float(value) + mean) / 2 if legacy and legacy[0] else float(value)
        return base - beta * std - gamma * conflict, value
    def apply(selected):
        state = parent.copy()
        for c in selected:
            if c["action"] == "delete":
                del state[c["target"]]
            else:
                state[c["target"]] = c["code"]
        return state
    obj0, q0 = score(parent)
    current, obj, value = parent, obj0, q0
    eligible = [c for c in pool if not (hard and c["blocked"])]
    chosen = []
    for _ in range(5):
        best = None
        best_gain = 1e-6
        used = {c["target"] for c in chosen}
        for c in eligible:
            if c["target"] in used or (c["action"] == "delete" and len(current) <= 3):
                continue
            nxt = apply(chosen + [c])
            o, v = score(nxt)
            if o - obj > best_gain and float(v - value) >= -1e-6:
                best_gain = o - obj
                best = (c, nxt, o, v)
        if not best:
            break
        c, current, obj, value = best
        chosen.append(c)
    while len(chosen) > 1:
        for i in range(len(chosen)):
            trial = chosen[:i] + chosen[i+1:]
            nxt = apply(trial)
            o, v = score(nxt)
            if o >= obj - 1e-7 and v >= value:
                chosen, current, obj, value = trial, nxt, o, v
                break
        else:
            break
    if not chosen and eligible:
        def gain(c):
            o, v = score(apply([c]))
            return round(o-obj0, 6), round(float(v-q0), 6)
        chosen = [max(eligible, key=gain)]
        current = apply(chosen)
        obj, value = score(current)
    accepted = value - q0 > Fraction(1, 100)
    trace = dict(accepted=accepted, delta_q=float(value-q0), delta_score=obj-obj0,
                 selected=[c["candidate_id"] for c in chosen])
    return current if accepted else parent, current, trace


SETTINGS = {
    "Q": (False, 0., 0.), "gate": (True, 0., 0.),
    "std": (False, .25, 0.), "conflict": (False, 0., .05),
    "no_gate": (False, .25, .05), "no_std": (True, 0., .05),
    "no_conflict": (True, .25, 0.), "all": (True, .25, .05),
    "half_std": (True, .125, .05), "half_conflict": (True, .25, .025),
    "double_std": (True, .5, .05), "double_conflict": (True, .25, .10),
}


PROBES = {
    "YouTube": ["lf_short_benign_no_promo", "lf_commercial_numeric_solicit"],
    "Yelp": ["lf_lex_pos_overall", "lf_lex_pos_staff_clean"],
    "AGnews": ["lf_biz_lex_net", "lf_sports_team_season_lex", "lf_tech_space_web_lex", "lf_biz_corp_fin_lex"],
    "job_scams": ["lf_pattern_apply_artifacts_scam"],
}


def fold_probe(y, k, parent, candidates, quality, reference):
    """Repartition Yelp valid only. Keep the first four source edits fixed for marginal costs."""
    staff = "lf_lex_pos_staff_clean"
    fifth = reference["Q"]["selected"][4]
    assert fifth.split(":")[2] == staff
    first_four = reference["Q"]["selected"][:4]
    assert reference["all"]["selected"][:4] == first_four
    prefix = parent.copy()
    for item in candidates:
        if item["candidate_id"] in first_four:
            assert item["action"] == "add"
            prefix[item["target"]] = item["code"]
    new = dict(prefix)
    new[staff] = next(c["code"] for c in candidates if c["candidate_id"] == fifth)
    scores, kept = [], 0
    for seed in range(200):
        idxs = folds(y, k, seed)

        @lru_cache(None)
        def parts(state):
            v, net, conflict = quality(state)
            vals = [float(q(y[ix], net[ix], k)) for ix in idxs]
            return v, float(np.std(vals)), conflict, float(np.mean(vals))

        old = parts(tuple(sorted(prefix.values())))
        now = parts(tuple(sorted(new.values())))
        gain = float(now[0] - old[0]) - .25*(now[1] - old[1]) - .05*(now[2] - old[2])
        scores.append(gain)
        # Rerun selection independently, without forcing the same first four.
        nxt, _, trace = choose(parent, candidates, parts, SETTINGS["all"])
        kept += int(staff in nxt)
        if seed == 43:
            assert trace["selected"] == reference["all"]["selected"]
    return dict(target=staff, seeds="0..199", n=len(scores), actual_gain=scores[43],
                positive_margin_given_first_four=sum(g > 1e-6 for g in scores),
                gain_quantiles_025_50_975=np.quantile(scores, [.025,.5,.975]).tolist(),
                retained_after_reselecting_from_parent=kept)


def commercial_branches(code, targets):
    """Distinguish the four positive exits, preserving short-circuit order and abstention."""
    branches = ["multiple_prices", "numeric_sequence", "income_or_paid", "price_with_commerce"]
    tree = ast.parse(code)
    exits = sorted((n for n in ast.walk(tree) if isinstance(n, ast.Return)
                    and isinstance(n.value, ast.Constant) and n.value.value == 1), key=lambda n:n.lineno)
    assert len(exits) == len(branches)
    for idx, node in enumerate(exits):
        node.value.value = idx
    result = {}
    for dst in targets:
        _, texts, y = split(dst, "test")
        which = cast(ast.unparse(tree), {}, texts)
        assert np.array_equal(np.where(which >= 0, 1, -1), targets[dst][code])
        result[dst] = {b:dict(votes=int((which == i).sum()), correct=int(((which == i) & (y == 1)).sum()))
                       for i,b in enumerate(branches)}
    return result


def replay(arm, src, cache):
    _, initial, rounds, actual = archive(arm, src)
    _, _, y = split(src, "valid")
    k, n = len(set(y)), len(y)
    src_codes = set(initial.values())
    for r in rounds:
        src_codes.update(c["code"] for c in r["pool"] if c["code"])
    with np.load(cache / f"{arm}-{src}.npz") as data:
        cols = {key: data[fingerprint(key)] for key in src_codes}
        targets = {dst: {key: data[dst+fingerprint(key)] for key in src_codes} for dst in PAIRS[src]}
    nt = len(next(iter(cols.values()))) - n
    gold = {dst: split(dst, "test")[2] for dst in PAIRS[src]}

    @lru_cache(None)
    def target_scores(state):
        return {dst: metrics(gold[dst], majority(targets[dst], state, k), k) for dst in PAIRS[src]}

    def test(state):
        return target_scores(tuple(sorted(state.values())))

    @lru_cache(None)
    def quality(state):
        pred = majority(cols, state, k, n)
        net = (pred == y).astype(int) - ((pred != y) & (pred >= 0))
        train = np.stack([cols[code][n:] for code in state])
        conflict = float((sum((train == c).any(axis=0).astype(int) for c in range(k)) > 1).mean())
        return q(y, net, k), net, conflict

    # The early seven sources' Full archives match the mixed Q/fold-mean objective.
    # Reproduce them separately from uniform comparisons with today's compiler.
    settings = dict(SETTINGS, archived_guard=(True, .25, .05, src not in TASKS))
    paths = {s: initial for s in settings}
    reference = "archived_guard" if arm == "full" else "Q"
    results, probes = [], {}
    for idx, r in enumerate(rounds, 1):
        dec, cr, parent = r["decision"], r["report"], r["parent"]
        assert dec["config"]["max_lf_changes"] == 5 and dec["epsilon"] == 0.01
        groups = folds(y, k, dec["config"]["feedback_seed"] + dec["round"])

        @lru_cache(None)
        def parts(state):
            v, net, conflict = quality(state)
            scores = [float(q(y[ix], net[ix], k)) for ix in groups]
            return v, float(np.std(scores)), conflict, float(np.mean(scores))

        for c in r["pool"]:
            c["blocked"] = gate(c, n, nt)
            assert c["overfit_rejected"] == (c["blocked"] and arm == "full")
        local, chain = {}, {}
        for setting, params in settings.items():
            nxt, candidate, trace = choose(parent, r["pool"], parts, params)
            if setting == reference:
                assert candidate == r["proposal"], (arm,src,idx,trace["selected"])
                assert set(trace["selected"]) == {c["candidate_id"] for c in r["pool"] if c["selected"]}
                assert trace["accepted"] == dec["accepted"] and abs(trace["delta_q"]-dec["delta_q"]) < 1e-10
                assert abs(trace["delta_score"]-cr["delta_obj"]) < 5.01e-7, (arm, src, idx, trace, cr["delta_obj"])
            local[setting] = dict(**trace, test=test(nxt))
            before = paths[setting]
            pool = [c for c in r["pool"] if (c["action"] == "add") != (c["target"] in before)]
            if before != parent:
                nxt, _, trace = choose(before, pool, parts, params)
            paths[setting] = nxt
            chain[setting] = dict(**trace, skipped=len(r["pool"])-len(pool), parent_changed=before != parent)
        # Score each edit selected with Q on the exact prefix where it was selected.
        marginal = []
        cur = parent.copy()
        for cid in local["Q"]["selected"]:
            c = next(x for x in r["pool"] if x["candidate_id"] == cid)
            prev = parts(tuple(sorted(cur.values())))
            if c["code"]:
                cur[c["target"]] = c["code"]
            else:
                del cur[c["target"]]
            new = parts(tuple(sorted(cur.values())))
            dq, ds, dc, _ = [float(x-z) for x,z in zip(new,prev)]
            item = dict(candidate=cid, gate=c["blocked"], train_hits=c["train_hits"],
                        delta_q=dq, std_cost=ds*.25, conflict_cost=dc*.05,
                        net=dq-.25*ds-.05*dc)
            if c["blocked"]:
                item.update(valid_hits=c["valid_hits"], valid_correct=c["valid_correct"], target_hits={})
                for dst in PAIRS[src]:
                    v = targets[dst][c["code"]]
                    item["target_hits"][dst] = dict(votes=int((v >= 0).sum()), correct=int((v == gold[dst]).sum()))
            marginal.append(item)
        if src == "Yelp" and arm == "no_overfit_guard" and idx == 1:
            probes["fold_sensitivity"] = fold_probe(y, k, parent, r["pool"], quality, local)
        results.append(dict(attempt=idx, local=local, chain=chain, marginal=marginal,
                            candidates=len(r["pool"]), blocked=sum(c["blocked"] for c in r["pool"]),
                            archived_micro_repair=dec["micro_repair_used"]))
    assert paths[reference] == actual
    for dst, stats in test(actual).items():
        loc = HERE / "full_transfer" if arm == "full" else ROOT / arm / "transfer"
        ref = next(r for r in read_json(loc/"summary.json")["directions"].values()
                   if r["source"] == src and r["target"] == dst)["aggregators"]["simple_vote"]
        assert abs(ref["weak_f1"]-stats["f1"]) < 1e-12
        assert abs(ref["coverage"]-stats["coverage"]) < 1e-12
    if arm == "no_overfit_guard" and src in PROBES:
        names = PROBES[src]
        for name in names:
            hits = {}
            for dst in PAIRS[src]:
                v = targets[dst][actual[name]]
                hits[dst] = dict(votes=int((v >= 0).sum()), correct=int((v == gold[dst]).sum()))
            probes[name] = dict(hits=hits, without=test({k:v for k,v in actual.items() if k != name}),
                                kept_intact=[s for s,path in paths.items() if path.get(name) == actual[name]])
        probes["without_group"] = test({k:v for k,v in actual.items() if k not in names})
        if src == "YouTube":
            probes["commercial_branches"] = commercial_branches(actual["lf_commercial_numeric_solicit"], targets)
    vote_stats = {}
    for dst in PAIRS[src]:
        hit = np.stack([targets[dst][actual[name]] >= 0 for name in actual])
        vote_stats[dst] = dict(lfs=len(hit), dormant=int((~hit.any(axis=1)).sum()),
                               mean_hit_rate=float(hit.mean()), largest_hit_rate=float(hit.mean(axis=1).max()))
    return dict(arm=arm, source=src, rounds=results, probes=probes, vote_stats=vote_stats,
                final={s:test(path) for s,path in paths.items()})


def retained_edits(trace):
    return set(trace["selected"]) if trace["accepted"] else set()


def summarize(items):
    rounds = [r for row in items for r in row["rounds"]]
    votes = [v for row in items for v in row["vote_stats"].values()]
    summary = dict(attempts=len(rounds), candidates=sum(r["candidates"] for r in rounds),
                   would_block=sum(r["blocked"] for r in rounds),
                   mean_vote_stats={k:fmean(v[k] for v in votes) for k in votes[0]}, settings={})
    for s in items[0]["final"]:
        final = [m for row in items for m in row["final"][s].values()]
        local = [(r["local"][s], r["local"]["all"]) for r in rounds]
        changes = [v["f1"] - b["test"][dst]["f1"] for a,b in local for dst,v in a["test"].items()]
        chain = [r["chain"][s] for r in rounds]
        summary["settings"][s] = dict(
            first_round_f1=fmean(m["f1"] for row in items for m in row["rounds"][0]["local"][s]["test"].values()),
            final_f1=fmean(x["f1"] for x in final),
            final_coverage=fmean(x["coverage"] for x in final),
            changed_local_selection_vs_all=sum(set(a["selected"]) != set(b["selected"]) for a,b in local),
            changed_local_retained_vs_all=sum(retained_edits(a) != retained_edits(b) for a,b in local),
            changed_local_acceptance_vs_all=sum(a["accepted"] != b["accepted"] for a,b in local),
            mean_local_f1_delta_vs_all=fmean(changes),
            chain_changed_parent_vs_archive=sum(r["parent_changed"] for r in chain),
            chain_skipped_edits=sum(r["skipped"] for r in chain))
    return summary


def generation_comparison(src):
    """Compare the actual archived evidence and replies before the first selection."""
    folders = [version_dir(a, src) for a in ARMS]

    def equal(file):
        return (folders[0] / file).read_bytes() == (folders[1] / file).read_bytes()

    files = [sorted(f.name for f in (p / "v2/results").glob("*_raw.txt")) for p in folders]
    assert files[0] == files[1] and "micro_repair_raw.txt" not in files[0]
    pools = [read_json(p / "v2/results/specialist_candidates.json")["candidates"] for p in folders]

    def bodies(pool):
        result = set()
        for item in pool:
            if item["action"] == "delete":
                continue
            fn = ast.parse(strip_code_fence(item["code"])).body[0]
            if ast.get_docstring(fn) is not None:
                fn.body.pop(0)
            fn.name = "lf"
            result.add(ast.dump(fn))
        return result

    return dict(same_v1=equal("v1/lfs.py"),
                same_evidence=[equal(f"v{i}/results/distilled_evidence.json") for i in range(2,6)],
                same_first_reply={f:equal("v2/results/" + f) for f in files[0]},
                first_pool_size={a:len(p) for a,p in zip(ARMS,pools)},
                shared_first_function_bodies=len(bodies(pools[0]) & bodies(pools[1])))


def run_replays(cache, jobs):
    results = sorted(parallel(replay, jobs, cache), key=lambda x: (x["arm"], x["source"]))
    assert len(results) == len(ARMS)*len(DATASETS)
    report = dict(
        settings=dict(SETTINGS, archived_guard="all, using (Q+fold_mean)/2 instead of Q for original seven sources"),
        notes=[
            "Settings are [hard gate, beta_std, gamma_conflict]. Metrics are fractions, direction means are unweighted.",
            "local: fixed archived parent and candidate pool including any archived micro-repairs. Test after acceptance.",
            "chain: start at v1 and replay all four archived pools, skipping edits with incompatible target names.",
            "final: target test after chain. No test labels are used for scoring edits, acceptance or generation.",
            "marginal: Q-selected changes in order, costs computed against each prefix with current guard coefficients.",
            "probes: remove specified final LF columns from the archived no_overfit_guard votes without retraining.",
        ],
        generation={src:generation_comparison(src) for src in DATASETS},
        summary={a:summarize([x for x in results if x["arm"] == a]) for a in ARMS},
        sources=results)
    path = HERE / "guard_replay.json"
    write_json(path, report)
    print("Wrote", path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    with TemporaryDirectory(prefix="resco_replay_") as temp:
        cache = Path(temp)
        parallel(prepare, args.jobs, cache)
        run_replays(cache, args.jobs)


if __name__ == "__main__":
    main()
