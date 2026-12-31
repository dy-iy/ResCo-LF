"""在新增数据集上运行 benchmark 的原版 ResCo-LF 迭代。"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from functools import wraps
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from threading import Lock

sys.dont_write_bytecode = True
for var in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[var] = "1"

from datasets import ROOT, REPO, TASKS, history, stage_splits, write_json

sys.path.insert(0, str(REPO / "benchmark"))
from core.workflow import ResCoConfig, load_dataset_tools, run_iterations
from core.llm import check_config


_FIT_LOCK = Lock()


def serial_fit(fn):
    # Snorkel 会重置进程级随机种子。不同数据集仅将标签模型拟合串行化。
    @wraps(fn)
    def fit(*args, **kwargs):
        with _FIT_LOCK:
            return fn(*args, **kwargs)
    return fit


def run_task(name, args):
    folder = ROOT / name
    retained, decisions = history(name)
    remaining = args.iterations - len(decisions)
    if args.iterations == 0:
        run_iterations(folder, args.version or retained, 0)
        return
    if remaining <= 0:
        print(f"{name} 已完成 {len(decisions)} 轮，保留 {retained}。")
        return
    if args.version and args.version != retained:
        raise ValueError(f"{name} 当前保留 {retained}，不能从 {args.version} 覆盖已有历史")
    config = ResCoConfig(max_lf_changes=args.max_lf_changes, feedback_seed=args.seed + len(decisions),
                         acceptance_epsilon=args.acceptance_epsilon, rejection_patience=max(4, args.iterations),
                         parallel_specialists=not args.sequential)
    print(f"{name} 从 {retained} 开始，还需评估 {remaining} 轮", flush=True)
    run_iterations(folder, retained, remaining, config=config)
    final, decisions = history(name)
    if len(decisions) != args.iterations:
        raise RuntimeError(f"{name} 未完成全部尝试")
    write_json(folder / "retained.json", dict(dataset=name, version=final, attempts=len(decisions),
               accepted=sum(item["accepted"] for item in decisions), model=os.getenv("DEEPSEEK_MODEL")))
    print(f"{name} 完成 {len(decisions)} 轮，保留 {final}", flush=True)


def main(default_dataset=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", nargs="+", choices=TASKS, default=[default_dataset] if default_dataset else list(TASKS))
    parser.add_argument("--iterations", type=int, default=4, help="从 v1 起的尝试总数，0 仅复评")
    parser.add_argument("--version", help="复评版本或续跑时核对的保留版本")
    parser.add_argument("--max-lf-changes", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--acceptance-epsilon", type=float, default=0.01)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--sequential", action="store_true", help="单个任务内串行调用专家")
    args = parser.parse_args()
    if args.iterations < 0 or args.jobs < 1:
        parser.error("迭代轮数不能为负，并行数必须为正")
    names = list(dict.fromkeys(args.dataset))
    if args.iterations and any(len(history(name)[1]) < args.iterations for name in names):
        check_config(ROOT)
    failures = []
    with TemporaryDirectory(prefix="resco_splits_") as temp:
        os.environ["RESCO_DATA_ROOT"] = temp
        for name in names:
            stage_splits(name, Path(temp))
            tools = load_dataset_tools(ROOT / name)
            runner = tools["runner"]
            runner.snorkel_aggregate = serial_fit(runner.snorkel_aggregate)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            jobs = {pool.submit(run_task, name, args): name for name in names}
            for future in as_completed(jobs):
                try:
                    future.result()
                except Exception as exc:
                    name = jobs[future]
                    print(f"{name} 中断，{type(exc).__name__} {exc}", file=sys.stderr, flush=True)
                    failures.append(name)
    if failures:
        raise SystemExit("未完成的任务 " + ", ".join(failures))


if __name__ == "__main__":
    main()
