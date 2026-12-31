"""Create train and test weak labels without fitting LR or changing the original results."""
import argparse
import csv
from concurrent.futures import ProcessPoolExecutor, as_completed
from votes import HERE, ROOT, SOURCES, gr, np, row_hash
from selection import select, CONFIGS

REFERENCE = ROOT / "ablations" / "full_transfer"
DIRECTIONS = {}
for cfg in sorted(REFERENCE.glob("*/*/config.json")):
    data = gr.read_json(cfg)
    if "SMS" not in (data["source_dataset"], data["target_dataset"]):
        DIRECTIONS[data["source_dataset"]] = (data["target_dataset"], cfg.parent)
assert len(DIRECTIONS) == 12


def cases(src):
    yield "source", src, src
    if src in DIRECTIONS:
        dst, folder = DIRECTIONS[src]
        yield "transfer", dst, folder.name


def archived_votes(folder, splits):
    state, _ = gr.rules((folder / "lfs.py").read_text(encoding="utf-8-sig"))
    matrices = {s:np.empty((len(ids), len(state)), dtype=np.int8) for s, ids in splits.items()}
    counts = dict.fromkeys(splits, 0)
    with (folder / "results/lf_votes.csv").open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        names = next(reader)[2:]
        assert set(names) == set(state)
        for part, rid, *values in reader:
            if part not in matrices:
                continue
            i = counts[part]
            assert splits[part][i] == rid
            matrices[part][i] = values
            counts[part] += 1
    assert all(counts[s]==len(ids) for s,ids in splits.items())
    return {s:{state[name]:col for name,col in zip(names, mat.T)} for s,mat in matrices.items()}


def label_source(src):
    start, states, cols, k = select(src)
    base = {}
    exec(compile(start, "<archived initial rules>", "exec"), base)
    used = set().union(*states.values())
    for kind, dataset, name in cases(src):
        ti, tx, _ = gr.split(dataset, "train")
        si, sx, _ = gr.split(dataset, "test")
        folder = HERE / "weak_labels" / kind
        folder.mkdir(parents=True, exist_ok=True)
        if kind == "source":
            train, test = cols, {}
            for i in range(1,6):
                test.update(archived_votes(gr.version_dir("full", src)/f"v{i}", {"test":si})["test"])
        else:
            ref = DIRECTIONS[src][1] / "versions/v1"
            by_split = archived_votes(ref, {"train":ti, "test":si})
            train, test = by_split["train"], by_split["test"]
            assert tuple(sorted(train)) == states["default"]
        missing = used - train.keys()
        print(name, "rules",len(used), "new train columns",len(missing),flush=True)
        for c in sorted(missing):
            train[c] = gr.cast(c, base, tx)
        for c in sorted(used - test.keys()):
            test[c] = gr.cast(c, base, sx)
        result = dict(train_ids=np.array(ti), test_ids=np.array(si), train_hash=row_hash(ti,tx),
                      test_hash=row_hash(si,sx), k=k, source=src, dataset=dataset)
        for label,state in states.items():
            result["train_"+label] = gr.majority(train,state,k).astype(np.int8)
            result["test_"+label] = gr.majority(test,state,k).astype(np.int8)
        count = len({result["train_"+s].tobytes() for s in CONFIGS})
        np.savez_compressed(folder / (name+".npz"), **result)
        print(name, count, "unique training vectors",flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", nargs="+", choices=SOURCES, default=SOURCES)
    parser.add_argument("--jobs", type=int, default=3)
    args = parser.parse_args()
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        jobs = {pool.submit(label_source,s):s for s in args.sources}
        for f in as_completed(jobs):
            f.result()
            print("Labeled",jobs[f],flush=True)
