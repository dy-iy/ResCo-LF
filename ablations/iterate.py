"""Complete the first four source-only attempts for one ablation at a time."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from functools import wraps
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
from threading import Lock

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from more_data_benchmark.datasets import TASKS, digest, read_json, stage_splits, write_json

FLAGS = {"no_residual": "enable_residual_guidance", "joint_agent": "enable_specialists",
         "no_set_level_selection": "enable_set_level_selection", "no_overfit_guard": "enable_overfit_guard"}
DATASETS = ("IMDb", "AGnews", "Yelp", "EDOS", "SMS", "YouTube", "Youtube_Collusion_Scam",
            "tripadvisor", "job_scams", "sentube_en", "huffpost_4", "rotten_tomatoes", "cmsb_en")
FIT_LOCK = Lock()


@contextmanager
def mapped_splits(root, names):
    """Make the six extra splits available without editing any source data."""
    if not any(name in TASKS for name in names):
        yield
        return
    old = os.environ.get("RESCO_DATA_ROOT")
    with TemporaryDirectory(prefix="resco_ablation_") as tmp:
        for name in names:
            if name in TASKS:
                stage_splits(name, Path(tmp), archive_root=root)
            else:
                source = Path(old or REPO / "data") / name
                shutil.copytree(source, Path(tmp) / name)
        os.environ["RESCO_DATA_ROOT"] = tmp
        try:
            yield
        finally:
            if old is None:
                os.environ.pop("RESCO_DATA_ROOT", None)
            else:
                os.environ["RESCO_DATA_ROOT"] = old


def run_with_data(folder, version, rounds, config, run_iterations):
    with mapped_splits(folder.parent, [folder.name]):
        return run_iterations(folder, version, rounds, config=config)


def history(folder):
    ref = "more_data_benchmark" if folder.name in TASKS else "benchmark"
    start = Path("versions/v1/lfs.py")
    if digest(folder / start) != digest(REPO / ref / folder.name / start):
        raise ValueError(f"Initial rules do not match: {folder}")
    retained, decisions = "v1", []
    for i in range(2, 6):
        path = folder / "versions" / f"v{i}" / "results/decision.json"
        if not path.exists():
            if (path.parents[1] / "simple_vote/metrics.json").exists():
                raise ValueError(f"Evaluated but missing decision: {path}")
            continue
        d = read_json(path)
        if (i != len(decisions) + 2 or d["parent_version"] != retained or d["candidate_version"] != f"v{i}"
                or d["split"] != "valid" or d["aggregator"] != "simple_vote"
                or d["config"][FLAGS[folder.parent.name]] or d["config"]["max_lf_changes"] != 5):
            raise ValueError(f"Wrong ablation, budget or version chain: {path}")
        decisions.append(d)
        if d["accepted"]:
            retained = f"v{i}"
    return retained, decisions


def serial_fit(fn):
    # Snorkel changes process-wide random seeds.
    @wraps(fn)
    def fit(*args, **kwargs):
        with FIT_LOCK:
            return fn(*args, **kwargs)
    return fit


def complete(folder, workflow):
    current, decisions = history(folder)
    todo = 4 - len(decisions)
    if not todo:
        return
    cfg = workflow.ResCoConfig(feedback_seed=42 + len(decisions), rejection_patience=4)
    if getattr(cfg, FLAGS[folder.parent.name]) is not False:
        raise ValueError(f"Wrong default for {folder.parent.name}")
    print(f"START {folder.parent.name}/{folder.name} {current} +{todo}", flush=True)
    workflow.run_iterations(folder, current, todo, config=cfg)
    retained, decisions = history(folder)
    if len(decisions) != 4:
        raise RuntimeError(f"Only {len(decisions)} attempts for {folder}")
    write_json(folder / "retained.json",
               dict(dataset=folder.name, version=retained, attempts=4, accepted=sum(d["accepted"] for d in decisions),
                    model=os.environ["DEEPSEEK_MODEL"], arm=folder.parent.name))
    print(f"DONE {folder.parent.name}/{folder.name} {retained}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arm", required=True, choices=FLAGS)
    parser.add_argument("--dataset", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--check", action="store_true", help="Validate archives and inputs without model calls")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    root = REPO / args.arm
    names = list(dict.fromkeys(args.dataset))
    pending = []
    for name in names:
        version, decisions = history(root / name)
        print(f"{args.arm}/{name}: {len(decisions)} attempts, {version}", flush=True)
        if len(decisions) < 4:
            pending.append(name)
    if not pending:
        return
    for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[key] = "1"
    sys.path.insert(0, str(root))
    from core import workflow
    from core.llm import check_config
    if not args.check:
        check_config(root)
    failures = []
    with mapped_splits(root, pending):
        for name in pending:
            tools = workflow.load_dataset_tools(root / name)
            if tools["task"].DATASET != name:
                raise ValueError(name)
            if args.check:
                tools["data"].load_data(root / name)
            runner = tools["runner"]
            runner.snorkel_aggregate = serial_fit(runner.snorkel_aggregate)
        if args.check:
            return
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futures = {pool.submit(complete, root / name, workflow): name for name in pending}
            for future in as_completed(futures):
                try:
                    future.result()
                except Exception as exc:
                    name = futures[future]
                    print(f"ERROR {name}: {type(exc).__name__} {exc}", flush=True)
                    failures.append(name)
    if failures:
        raise SystemExit("Incomplete: " + ", ".join(failures))


if __name__ == "__main__":
    main()
