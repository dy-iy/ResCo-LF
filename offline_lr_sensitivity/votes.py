"""Prepare full-method candidate votes for source selection. Only archived scripts and local CSVs."""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import argparse
import hashlib

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from ablations import guard_replay as gr
import numpy as np

SOURCES = ("IMDb", "AGnews", "Yelp", "job_scams", "tripadvisor", "rotten_tomatoes",
           "huffpost_4", "EDOS", "Youtube_Collusion_Scam", "cmsb_en", "sentube_en", "YouTube", "SMS")


def row_hash(index, texts):
    h = hashlib.sha256()
    for rid, text in zip(index, texts, strict=True):
        h.update((rid + "\0" + text + "\0").encode("utf-8"))
    return h.hexdigest()


def cast_part(name, start, codes, index, parts):
    # Strided chunks balance long reviews across workers without copying large matrices over IPC.
    texts = [text for split in ("valid", "train")
             for text in gr.split(name, split)[1][index::parts]]
    env = {}
    exec(compile(start, "<archived initial rules>", "exec"), env)
    return index, [gr.cast(code, env, texts) for code in codes]


def prepare(src, workers):
    start, initial, rounds, _ = gr.archive("full", src)
    ti, tx, _ = gr.split(src, "train")
    vi, vx, y = gr.split(src, "valid")
    n, nt = len(y), len(ti)
    states = [initial, *(r["proposal"] for r in rounds)]
    cols = gr.source_columns(gr.version_dir("full", src), states, ti, vi)
    candidates = [c for r in rounds for c in r["pool"] if c["code"]]
    missing = sorted({c["code"] for c in candidates} - cols.keys())
    for code in missing:
        cols[code] = np.empty(n + nt, dtype=np.int8)
    print(src, "restored", len(cols)-len(missing), "new", len(missing), "parts", workers, flush=True)
    if missing:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            jobs = [pool.submit(cast_part, src, start, missing, i, workers) for i in range(workers)]
            for f in as_completed(jobs):
                i, chunks = f.result()
                for code, v in zip(missing, chunks, strict=True):
                    nv = len(range(i, n, workers))
                    cols[code][:n][i::workers] = v[:nv]
                    cols[code][n:][i::workers] = v[nv:]
    for c in candidates:
        v = cols[c["code"]]
        assert (v[:n]>=0).sum() == c["valid_hits"] and (v[n:]>=0).sum() == c["train_hits"]
        assert (v[:n]==y).sum() == c["valid_correct"]
    folder = HERE / "source_votes"
    folder.mkdir(exist_ok=True)
    np.savez_compressed(folder / (src+".npz"), valid_digest=row_hash(vi, vx), train_digest=row_hash(ti, tx),
                        **{gr.fingerprint(code): v for code, v in cols.items()})
    print(src, "verified", len(candidates), "candidate columns", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=5)
    parser.add_argument("--sources", nargs="+", choices=SOURCES, default=SOURCES)
    args = parser.parse_args()
    for source in args.sources:
        prepare(source, args.workers if source in ("IMDb", "Yelp", "AGnews", "job_scams", "tripadvisor") else 1)
