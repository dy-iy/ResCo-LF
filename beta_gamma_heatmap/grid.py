"""Replay the 3x3 beta/gamma grid. No generation, no edits to prior experiment files."""
import csv
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from statistics import fmean
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "offline_lr_sensitivity"
sys.path.insert(0, str(OLD))
from votes import gr, np, row_hash
from selection import choose

PAIRS = (
    ("YouTube","sentube_en","YouTube","SenTube"),
    ("IMDb","rotten_tomatoes","IMDb","RottenTomatoes"),
    ("Yelp","tripadvisor","Yelp","TripAdvisor"),
    ("AGnews","huffpost_4","AGNews","HuffPost"),
    ("EDOS","cmsb_en","EDOS","CMSB"),
)
BETA = (0.125, 0.25, 0.5)
GAMMA = (0.025, 0.05, 0.1)
GRID = [(b,g) for g in GAMMA for b in BETA]
DEFAULT = (0.25,0.05)


def cases():
    for a,b,x,y in PAIRS:
        yield a,b,x+"_to_"+y
        yield b,a,y+"_to_"+x


def key(b,g):
    return f"b{b}_g{g}"


def previous(b,g):
    if (b,g) == DEFAULT:
        return "default"
    if b == DEFAULT[0]:
        return f"gamma_{g}"
    if g == DEFAULT[1]:
        return f"beta_{b}"
    return None


def select_grid(src):
    start, initial, rounds, retained = gr.archive("full",src)
    ti,tx,_ = gr.split(src,"train")
    vi,vx,y = gr.split(src,"valid")
    n,nt,k = len(vi),len(ti),len(set(y))
    codes = set(initial.values())
    groups = []
    for r in rounds:
        d = r["decision"]
        groups.append(gr.folds(y,k,d["config"]["feedback_seed"]+d["round"]))
        for c in r["pool"]:
            c["blocked"] = gr.gate(c,n,nt)
            assert c["blocked"] == c["overfit_rejected"]
            if c["code"]:
                codes.add(c["code"])
    with np.load(OLD/"source_votes"/(src+".npz"),allow_pickle=False) as z:
        assert str(z["train_digest"]) == row_hash(ti,tx)
        assert str(z["valid_digest"]) == row_hash(vi,vx)
        cols = {c:z[gr.fingerprint(c)] for c in codes}

    @lru_cache(None)
    def stats(state):
        p = gr.majority(cols,state,k,n)
        net = (p==y).astype(int)-((p!=y)&(p>=0))
        train = np.stack([cols[c][n:] for c in state])
        clash = sum((train==a).any(axis=0).astype(int) for a in range(k)) > 1
        return gr.q(y,net,k),net,float(clash.mean())

    @lru_cache(None)
    def parts(i,state):
        value,net,conflict = stats(state)
        fold_scores = [float(gr.q(y[ix],net[ix],k)) for ix in groups[i]]
        return value,float(np.std(fold_scores)),conflict

    history = gr.read_json(OLD/"selections"/(src+".json"))["settings"]
    selections,states = {},{}
    for b,g in GRID:
        label = key(b,g)
        state = initial
        traces = []
        for i,r in enumerate(rounds):
            pool = [c for c in r["pool"] if (c["action"]=="add") != (c["target"] in state)]
            state,proposal,trace = choose(state,pool,lambda s:parts(i,s),5,b,g,0.01)
            trace["skipped"] = [c["candidate_id"] for c in r["pool"] if c not in pool]
            traces.append(trace)
            if (b,g)==DEFAULT:
                assert proposal == r["proposal"] and trace["accepted"] == r["decision"]["accepted"]
        hashes = {name:gr.fingerprint(c) for name,c in state.items()}
        ref = previous(b,g)
        if ref:
            assert hashes == history[ref]["final_rules"]
            assert all(a["selected"]==q["selected"] and a["accepted"]==q["accepted"]
                       for a,q in zip(traces,history[ref]["rounds"],strict=True))
        # A final script is identical only if names, order and the entire code of every LF match.
        exact = [s for s,x in history.items() if list(x["final_rules"].items())==list(hashes.items())]
        selections[label] = dict(beta=b,gamma=g,rounds=traces,final_rules=hashes,
                                 matching_config=ref or (exact[0] if exact else None))
        if ref:
            assert ref in exact
        states[label] = state
    assert states[key(*DEFAULT)] == retained
    out = HERE/"traces"
    out.mkdir(exist_ok=True)
    gr.write_json(out/(src+".json"),selections)
    return selections, states, start, {c:v[n:] for c,v in cols.items()}, k


if __name__=="__main__":
    for src,_,_ in cases():
        sel,states,*_ = select_grid(src)
        print(src, [v["matching_config"] for v in sel.values()],flush=True)
