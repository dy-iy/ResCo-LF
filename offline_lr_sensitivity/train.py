"""Fit on each distinct complete weak-label vector. Use only validation labels to select C."""
import argparse
import gc
import hashlib
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from label import SOURCES, cases, HERE, gr, np, row_hash, CONFIGS


def train_case(job):
    from lr_model import fit_lr, C_VALUES, TFIDF
    import sklearn

    kind, name, data = job
    file = HERE / "weak_labels" / kind / (name + ".npz")
    folder = HERE / "results" / kind
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / name
    dest.mkdir(exist_ok=True)
    ti, tx, _ = gr.split(data, "train")
    vi, vx, vy = gr.split(data, "valid")
    si, sx, sy = gr.split(data, "test")
    hashes = dict(train=row_hash(ti, tx), valid=row_hash(vi, vx), test=row_hash(si, sx),
                  valid_gold=hashlib.sha256(vy.tobytes()).hexdigest(),
                  test_gold=hashlib.sha256(sy.tobytes()).hexdigest())
    with np.load(file, allow_pickle=False) as a:
        assert str(a["dataset"]) == data
        assert a["train_ids"].tolist() == ti and a["test_ids"].tolist() == si
        assert str(a["train_hash"]) == hashes["train"] and str(a["test_hash"]) == hashes["test"]
        k = int(a["k"])
        assert k == len(set(vy)) == len(set(sy))
        source = str(a["source"])
        train = {s:a["train_"+s] for s in CONFIGS}
        weak = {s:gr.metrics(sy,a["test_"+s],k) for s in CONFIGS}

    run = dict(kind=kind, name=name, dataset=data, source=source, k=k, train_size=len(ti),
               valid_size=len(vi), test_size=len(si), inputs=hashes,
               setup=dict(sklearn=sklearn.__version__, numpy=np.__version__, tfidf=TFIDF,
                          grid=C_VALUES, criterion="class 1 F1" if k==2 else "macro F1",
                          solver="liblinear" if k==2 else "lbfgs", seed=42, max_iter=2000),
               settings={}, fits={})
    outputs = dict(valid_ids=np.array(vi), test_ids=np.array(si), valid_gold=vy, test_gold=sy)
    fits = {}
    print("START",kind,name,len(set(v.tobytes() for v in train.values())),flush=True)
    for setting, target in train.items():
        key = target.tobytes()
        if key not in fits:
            t = time.monotonic()
            res = fit_lr(tx, target, vx, vy, sx, sy, k)
            for part in ("valid","test"):
                pred = res.pop(part + "_pred")
                if pred is not None:
                    outputs[part+"_"+setting] = np.asarray(pred, dtype=np.int8)
            res["train_y_sha256"] = hashlib.sha256(key).hexdigest()
            run["fits"][setting] = res
            fits[key] = setting
            print(kind, name, setting, res["status"], res["test_f1"], round(time.monotonic()-t,1), "s",flush=True)
            gc.collect()
        run["settings"][setting] = dict(fit=fits[key], weak=weak[setting])
    np.savez_compressed(dest / "predictions.npz", **outputs)
    gr.write_json(dest / "metrics.json", run)
    return name


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", nargs="+", choices=SOURCES, default=SOURCES)
    parser.add_argument("--domains", nargs="+", choices=["source","transfer"], default=["source","transfer"])
    parser.add_argument("--jobs",type=int,default=2)
    parser.add_argument("--resume",action="store_true", help="Skip completed cases for unchanged inputs only")
    parser.add_argument("--size", choices=["all","big","small"],default="all")
    args = parser.parse_args()
    jobs = [(domain, name, data) for src in args.sources for domain, data, name in cases(src)
            if domain in args.domains and (args.size=="all" or (args.size=="big")==(data=="AGnews"))]
    jobs = [j for j in jobs if not(args.resume and (HERE/"results"/j[0]/j[1]/"metrics.json").is_file())]
    # Releasing each task's worker bounds peak RSS for disjoint 100k-feature vocabularies.
    for offset in range(0,len(jobs),args.jobs):
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            batch = [pool.submit(train_case,j) for j in jobs[offset:offset+args.jobs]]
            for f in as_completed(batch):
                print("FINISHED",f.result(),flush=True)
