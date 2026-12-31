"""Evaluate retained live runs with the original simple-vote TF-IDF + LR trainers.

Run once for all ready tasks, or use --watch 30 while the eight groups are running.
The center cell always comes from the archived first four decisions and their LR
results. This program never generates candidates or invokes an LLM.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import contextmanager
import csv
from importlib import import_module
import os
from pathlib import Path
import re
import shutil
from statistics import fmean
import sys
from tempfile import TemporaryDirectory
import time

sys.dont_write_bytecode = True
# Some frozen LF sets issue > 512 distinct searches per document. Keep the same
# Python re engine and flags but avoid recompiling these patterns on every row.
if hasattr(re, "_MAXCACHE"):
    re._MAXCACHE = max(8192, re._MAXCACHE)
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from ablations import domain, transfer
from more_data_benchmark.datasets import TASKS, digest, read_json, stage_splits

AGG = "simple_vote"
CASES = (
    "YouTube_to_SenTube", "SenTube_to_YouTube",
    "IMDb_to_RottenTomatoes", "RottenTomatoes_to_IMDb",
    "Yelp_to_TripAdvisor", "TripAdvisor_to_Yelp",
    "AGNews_to_HuffPost", "HuffPost_to_AGNews",
    "EDOS_to_CMSB", "CMSB_to_EDOS",
)
GRID = [(b, g) for g in (0.025, 0.05, 0.1) for b in (0.125, 0.25, 0.5)]
DEFAULT = (0.25, 0.05)


def paths(cell, key):
    group, src, _ = transfer.DIRECTIONS[key]
    if cell == DEFAULT:
        folder = ROOT / ("more_data_benchmark" if src in TASKS else "benchmark") / src
        return "full", folder, transfer.output_dir("full") / group / key
    arm = f"{cell[0]}_{cell[1]}"
    return arm, HERE / arm / src, HERE / arm / "transfer" / group / key


def retained(cell, folder):
    outcome = domain.retained(folder)
    if outcome is None:
        raise ValueError(f"{folder} 未完成四次验收")
    version, accepted = outcome
    if cell != DEFAULT:
        record = read_json(folder / "retained.json")
        if (record["version"] != version.name or record["attempts"] != 4
                or record["dataset"] != folder.name or record["accepted"] != accepted
                or (record["beta_std"], record["gamma_conflict"]) != cell):
            raise ValueError(f"{folder} 保留版、参数或尝试次数不符")
        ref = ROOT / ("more_data_benchmark" if folder.name in TASKS else "benchmark") / folder.name
        for path in ("versions/v1/lfs.py", "versions/v2/results/specialist_candidates.json"):
            if digest(folder / path) != digest(ref / path):
                raise ValueError(f"{folder / path} 与共享初始条件不符")
        cfg = read_json(ref / "versions/v2/results/decision.json")["config"]
        cfg.update(beta_std=cell[0], gamma_conflict=cell[1])
        for i in range(1, 5):
            decision = read_json(folder / f"versions/v{i+1}/results/decision.json")
            if decision["round"] != i or decision["config"] != cfg:
                raise ValueError(f"{folder} 第 {i} 轮参数或开关与指定配置不符")
    return version, accepted


@contextmanager
def source_data(folder):
    """Rebuild the benchmark's temporary CSV view without updating run records."""
    src = folder.name
    old = os.environ.get("RESCO_DATA_ROOT")
    try:
        if src not in TASKS:
            os.environ["RESCO_DATA_ROOT"] = str(ROOT / "data")
            yield read_json(ROOT / "data" / src / "split.json")
            return
        with TemporaryDirectory(prefix="lr_splits_", dir=HERE) as tmp:
            root = Path(tmp)
            # stage_splits checks the initial LF hash and writes a split receipt.
            # Give it its own receipt directory, then compare the live receipt.
            archive = root / "archive"
            initial = archive / src / "versions/v1/lfs.py"
            initial.parent.mkdir(parents=True)
            shutil.copyfile(folder / "versions/v1/lfs.py", initial)
            meta = stage_splits(src, root, archive_root=archive)
            if digest(root / src / "split.json") != digest(folder / "split.json"):
                raise ValueError(f"{folder} 原始与重建划分不符")
            os.environ["RESCO_DATA_ROOT"] = tmp
            yield meta
    finally:
        if old is None:
            os.environ.pop("RESCO_DATA_ROOT", None)
        else:
            os.environ["RESCO_DATA_ROOT"] = old


def source_lr(version, train):
    folder = version.parents[1]
    src = folder.name
    weak, hashes = domain.inputs(version, AGG)
    lr = domain.cached(version, AGG, weak, hashes)
    if lr is None and train:
        package = "more_data_benchmark" if src in TASKS else "benchmark"
        trainer = import_module(f"{package}.{src}.tools.train_logistic")
        trainer.TASK_DIR = folder
        if src == "SMS":
            trainer.BENCHMARK_DIR = folder
        with source_data(folder) as meta:
            domain.fit(trainer, version, AGG, trainer.load_data(folder), meta, weak, hashes)
        lr = domain.cached(version, AGG, weak, hashes)
    if lr is None:
        raise ValueError(f"{version} 缺少本域 LR")
    return lr


@contextmanager
def simple_vote_only(train):
    # Both the source-freezing helper and the transfer voting helper consult
    # their own aggregator lists. Run the original code for simple_vote only.
    modules = [transfer]
    if train:
        modules.append(import_module("transfer.reverse.run_transfer"))
    original = [m.AGGREGATORS for m in modules]
    try:
        for mod in modules:
            mod.AGGREGATORS = (AGG,)
        yield
    finally:
        for mod, choices in zip(modules, original):
            mod.AGGREGATORS = choices


def evaluate(cell, key, allow_fit, vote_jobs=1):
    arm, folder, target = paths(cell, key)
    version, accepted = retained(cell, folder)
    train = allow_fit and cell != DEFAULT
    print(f"LR {arm} {key} {version.name}", flush=True)
    source = source_lr(version, train)
    frozen = target / "versions/v1"
    output = frozen / AGG / "tfidf_lr_results"
    with simple_vote_only(train):
        if train and not (output / "metrics.json").is_file():
            transfer.run_direction(arm, key, version, target, jobs=vote_jobs)
        # Verify the frozen script, label order, weak labels and training hashes.
        transfer.inspect(arm, key, version, target)
    transferred = read_json(output / "metrics.json")
    _, src, dst = transfer.DIRECTIONS[key]
    rows = []
    for kind, name, dataset, base, lr in (
            ("source", src, src, version, source),
            ("transfer", key, dst, frozen, transferred)):
        metrics = base / AGG / "tfidf_lr_results/metrics.json"
        status = lr.get("status", "completed")
        if status == "completed":
            if not all((metrics.parent / f"{s}_predictions.csv").is_file() for s in ("valid", "test")):
                raise ValueError(f"{metrics} 缺少验证或测试预测")
            f1, acc = 100 * lr["test"]["macro_f1"], 100 * lr["test"]["accuracy"]
            c = lr["config"]["logistic_regression"]["C"]
            if c != max(lr["tuning"], key=lambda r: r["selection_score"])["C"]:
                raise ValueError(f"{metrics} 验证集 C 选择不符")
        elif status == "skipped_single_class":
            f1 = acc = c = None
        else:
            raise ValueError(f"{metrics} LR 状态异常")
        rows.append(dict(beta=cell[0], gamma=cell[1], domain=kind, source=src,
                         dataset=dataset, case=name, status=status, lr_f1_pct=f1,
                         accuracy_pct=acc, C=c, train_size=lr["train"]["used"],
                         source_version=version.name, accepted=accepted,
                         origin="archive_4" if cell == DEFAULT else "live_4",
                         metrics=Path(os.path.relpath(metrics, HERE)).as_posix()))
    return rows


def write_csv(name, rows):
    with (HERE / name).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def summarize(results):
    ordered = [r for cell in GRID for key in CASES for r in results.get((cell, key), ())]
    write_csv("by_case.csv", ordered)
    # Do not publish a partial mean as a ten-task mean. If missing training
    # classes prevent any fits, also give a matched comparison on the intersection.
    complete = [cell for cell in GRID if all((cell, key) in results for key in CASES)]
    grid = [dict(beta=b, gamma=g) for b, g in complete]
    for i, kind in enumerate(("source", "transfer")):
        scores = {cell: {key: results[cell, key][i]["lr_f1_pct"] for key in CASES}
                  for cell in complete}
        common = [key for key in CASES if all(s[key] is not None for s in scores.values())]
        for cell, row in zip(complete, grid):
            observed = [v for v in scores[cell].values() if v is not None]
            row[kind + "_lr_pct"] = fmean(observed) if len(observed) == len(CASES) else None
            row[kind + "_n"] = len(observed)
            row[kind + "_common_n"] = len(common)
            row[kind + "_common_pct"] = fmean(scores[cell][k] for k in common) if common else None
            row[kind + "_delta_pp"] = (fmean(scores[cell][k] - scores[DEFAULT][k] for k in common)
                                       if common else None)
    write_csv("grid.csv", grid)
    print(f"LR finished {len(results) - len(CASES)}/80 live pairs, complete cells {len(grid)}/9", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1, help="独立 LR 工作进程数")
    parser.add_argument("--vote-jobs", type=int, default=1, help="迁移投票进程数，使用原始分块和串行抽查")
    parser.add_argument("--watch", type=int, default=0, help="每隔若干秒检查新完成的迭代，默认只扫一次")
    parser.add_argument("--only-report", action="store_true", help="仅校验已有结果，禁止训练")
    parser.add_argument("--strict", action="store_true", help="若九组尚未全部完成则返回非零退出码")
    args = parser.parse_args()
    if args.jobs < 1 or args.vote_jobs < 1 or args.watch < 0 or (args.watch and args.only_report):
        parser.error("并发数需为正，轮询间隔不能为负，轮询不能与仅汇总同时使用")
    results = {(DEFAULT, key): evaluate(DEFAULT, key, False) for key in CASES}
    todo = [(cell, key) for cell in GRID if cell != DEFAULT for key in CASES]
    failed = set()
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        while True:
            ready = [(cell, key) for cell, key in todo
                     if (cell, key) not in results and (cell, key) not in failed
                     and (paths(cell, key)[1] / "retained.json").is_file()]
            tasks = {pool.submit(evaluate, cell, key, not args.only_report, args.vote_jobs): (cell, key)
                     for cell, key in ready}
            for future in as_completed(tasks):
                item = tasks[future]
                try:
                    results[item] = future.result()
                except Exception as exc:
                    failed.add(item)
                    print(f"ERROR {item} {type(exc).__name__} {exc}", file=sys.stderr, flush=True)
                else:
                    summarize(results)
            if not args.watch or len(results) + len(failed) == len(CASES) * len(GRID):
                break
            time.sleep(args.watch)
    summarize(results)
    if failed or (args.strict and len(results) != len(CASES) * len(GRID)):
        raise SystemExit(f"LR 尚有 {len(CASES) * len(GRID) - len(results)} 项未完成，失败项 {sorted(failed)}")


if __name__ == "__main__":
    main()
