"""Use the retained LF sets for source/transfer LR. Check archived inputs before sharing a fit."""
import csv
import hashlib
import sys
from statistics import fmean
from grid import HERE, OLD, GRID, key, select_grid, cases, gr, np, row_hash, previous
from lr_model import fit_lr
from sklearn.metrics import f1_score


def evaluate(src, dataset, case, kind, selections, states, start, source_cols, k):
    ti,tx,_ = gr.split(dataset,"train")
    vi,vx,vy = gr.split(dataset,"valid")
    si,sx,sy = gr.split(dataset,"test")
    base = OLD/"results"/kind/case
    run = gr.read_json(base/"metrics.json")
    assert run["dataset"] == dataset and run["source"]==src and run["k"]==k
    assert run["inputs"] == dict(train=row_hash(ti,tx), valid=row_hash(vi,vx), test=row_hash(si,sx),
        valid_gold=hashlib.sha256(vy.tobytes()).hexdigest(), test_gold=hashlib.sha256(sy.tobytes()).hexdigest())
    with np.load(OLD/"weak_labels"/kind/(case+".npz"),allow_pickle=False) as w:
        assert np.array_equal(w["train_ids"],ti)
        original = {s:w["train_"+s] for s in run["settings"]}
    with np.load(base/"predictions.npz",allow_pickle=False) as p:
        assert np.array_equal(p["test_ids"],si) and np.array_equal(p["test_gold"],sy)
        assert np.array_equal(p["valid_ids"],vi) and np.array_equal(p["valid_gold"],vy)
        predictions = {s:p["test_"+s] for s,f in run["fits"].items() if f["status"]=="completed"}
    env = {}
    exec(compile(start, "<archived initial LFs>", "exec"),env)
    cols = source_cols if kind=="source" else {}
    fresh = {}
    for b,g in GRID:
        label = key(b,g)
        ref = selections[label]["matching_config"]
        if kind=="source" or not ref:
            for c in states[label].values():
                if c not in cols:
                    cols[c] = gr.cast(c,env,tx)
            labels = gr.majority(cols,states[label].values(),k).astype(np.int8)
            if ref:
                assert np.array_equal(labels,original[ref])
        else:
            labels = original[ref]
        same = ref or next((s for s,y in original.items() if np.array_equal(labels,y)),None)
        sha = hashlib.sha256(labels.tobytes()).hexdigest()
        if same:
            fitname = run["settings"][same]["fit"]
            model = run["fits"][fitname]
            assert model["train_y_sha256"]==sha and np.array_equal(original[fitname], labels)
            pred = predictions[fitname]
            origin = "same_script" if ref else "same_labels"
        else:
            if sha not in fresh:
                print("New fit",case,label,flush=True)
                m = fit_lr(tx,labels,vx,vy,sx,sy,k)
                assert m["status"]=="completed"
                fresh[sha] = (label,m)
                out = HERE/"additional_fits"/kind/case
                out.mkdir(exist_ok=True,parents=True)
                gr.write_json(out/(label+".json"),m)
                np.savez_compressed(out/(label+".npz"),train_ids=np.array(ti),train_y=labels,
                                    valid_ids=np.array(vi),valid_y=vy,test_ids=np.array(si),test_y=sy)
            fitname,model = fresh[sha]
            pred = np.asarray(model["test_pred"])
            origin = "grid_fit"
        assert model["status"]=="completed"
        assert model["counts"]==np.bincount(labels[labels>=0],minlength=k).tolist()
        assert model["selected_c"]==max(model["tuning"],key=lambda t:t["selection_score"])["C"]
        assert abs(f1_score(sy,pred,average="macro")-model["test_f1"])<1e-12
        if previous(b,g):
            assert ref==previous(b,g)
        yield dict(beta=b,gamma=g,domain=kind,source=src,dataset=dataset,case=case,
                   lr_f1_pct=100*model["test_f1"],accuracy_pct=100*model["test_accuracy"],
                   C=model["selected_c"],train_size=sum(model["counts"]),origin=origin,
                   matching_config=same,fit_key=fitname,train_sha256=sha)


def write_csv(name,rows):
    with (HERE/name).open("w",encoding="utf-8-sig",newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def main():
    rows = []
    for src,dst,name in cases():
        print("Scoring",src,"and",name,flush=True)
        result = select_grid(src)
        rows.extend(evaluate(src,src,src,"source",*result))
        rows.extend(evaluate(src,dst,name,"transfer",*result))
    assert len(rows)==180
    summary=[]
    for b,g in GRID:
        selected=[r for r in rows if (r["beta"],r["gamma"])==(b,g)]
        cell=dict(beta=b,gamma=g)
        for kind in ("source","transfer"):
            group = [r for r in selected if r["domain"]==kind]
            assert len(group)==len(set(r["case"] for r in group))==10
            cell[kind+"_lr_pct"] = fmean(r["lr_f1_pct"] for r in group)
        summary.append(cell)
        print(cell)
    write_csv("by_case.csv",rows)
    write_csv("grid.csv",summary)


if __name__=="__main__":
    main()
