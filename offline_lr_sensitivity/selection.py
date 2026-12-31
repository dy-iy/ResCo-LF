"""One-at-a-time sensitivity of the four-attempt selector. Never load test labels here."""
from functools import lru_cache
from fractions import Fraction
from votes import HERE, gr, np, row_hash

DEFAULTS = dict(T=4, B=5, beta=0.25, gamma=0.05, epsilon=0.01)
GRID = dict(T=[1, 2, 3, 4], B=[1, 3, 4, 5, 6, None],
            beta=[0, 0.125, 0.25, 0.5], gamma=[0, 0.025, 0.05, 0.1],
            epsilon=[0, 0.005, 0.01, 0.02])


def key(field, value):
    if value == DEFAULTS[field]:
        return "default"
    return f"{field}_{value if value is not None else 'uncapped'}"


CONFIGS = {"default": DEFAULTS}
for field, values in GRID.items():
    for value in values:
        CONFIGS[key(field, value)] = {**DEFAULTS, field: value}


# Adapted from ablations/guard_replay.py:choose. Keep the hard gate on, vary cap and epsilon.
def choose(parent, pool, parts, cap, beta, gamma, epsilon):
    """Match the original strict gain, backward pruning, fallback and outer acceptance."""
    def score(state):
        value, std, conflict = parts(tuple(sorted(state.values())))
        return float(value) - beta * std - gamma * conflict, value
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
    eligible = [c for c in pool if not c["blocked"]]
    chosen = []
    for _ in range(cap if cap is not None else len(eligible)):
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
    accepted = value - q0 > Fraction(str(epsilon))
    trace = dict(accepted=accepted, delta_q=float(value-q0), delta_score=obj-obj0,
                 selected=[c["candidate_id"] for c in chosen])
    return current if accepted else parent, current, trace



def replay(src, configs, *, exact_gains=False):
    """Replay only the requested settings, without overwriting archived results."""
    start, initial, rounds, retained = gr.archive("full", src)
    ti, tx, _ = gr.split(src, "train")
    vi, vx, y = gr.split(src, "valid")
    n, nt, k = len(y), len(ti), len(set(y))
    code = set(initial.values())
    for r in rounds:
        for c in r["pool"]:
            c["blocked"] = gr.gate(c, n, nt)
            assert c["blocked"] == c["overfit_rejected"]
            if c["code"]:
                code.add(c["code"])
    with np.load(HERE / "source_votes" / f"{src}.npz", allow_pickle=False) as archive:
        assert str(archive["valid_digest"]) == row_hash(vi, vx)
        assert str(archive["train_digest"]) == row_hash(ti, tx)
        cols = {c: archive[gr.fingerprint(c)] for c in code}

    @lru_cache(None)
    def quality(state):
        pred = gr.majority(cols, state, k, n)
        net = (pred == y).astype(int) - ((pred != y) & (pred >= 0))
        train = np.stack([cols[c][n:] for c in state])
        conflict = float((sum((train == j).any(axis=0).astype(int) for j in range(k)) > 1).mean())
        return gr.q(y, net, k), net, conflict

    @lru_cache(None)
    def parts(state, attempt):
        value, net, conflict = quality(state)
        scores = [float(gr.q(y[ix], net[ix], k)) for ix in groups[attempt]]
        return value, float(np.std(scores)), conflict

    groups = [gr.folds(y, k, r["decision"]["config"]["feedback_seed"] + r["decision"]["round"])
              for r in rounds]
    states, traces = {}, {}
    for label, cfg in configs.items():
        state, decisions = initial, []
        for i, r in enumerate(rounds[:cfg["T"]]):
            pool = [c for c in r["pool"] if (c["action"] == "add") != (c["target"] in state)]
            before = state
            state, proposal, trace = choose(state, pool, lambda s: parts(s, i),
                                            cfg["B"], cfg["beta"], cfg["gamma"], cfg["epsilon"])
            trace.update(attempt=i+1, parent_changed=before != r["parent"],
                         skipped=[c["candidate_id"] for c in r["pool"] if c not in pool])
            if exact_gains:
                gain = quality(tuple(sorted(proposal.values())))[0] - quality(tuple(sorted(before.values())))[0]
                assert float(gain) == trace["delta_q"]
                trace["exact_gain"] = str(gain)
            if label == "default":
                # Historical scoring differed slightly; the selected sets and acceptance coincide.
                assert before == r["parent"] and proposal == r["proposal"]
                assert trace["accepted"] == r["decision"]["accepted"]
                assert abs(trace["delta_q"] - r["decision"]["delta_q"]) < 1e-10
            decisions.append(trace)
        if label == "default":
            assert state == retained
        states[label] = tuple(sorted(state.values()))
        traces[label] = dict(config=cfg, rounds=decisions,
                             final_rules={name: gr.fingerprint(c) for name, c in state.items()})

    return start, states, {c:v[n:] for c,v in cols.items()}, k, traces


def select(src):
    start, states, train, k, traces = replay(src, CONFIGS)
    output = HERE / "selections"
    output.mkdir(exist_ok=True)
    gr.write_json(output / (src + ".json"), dict(source=src, settings=traces))
    return start, states, train, k
