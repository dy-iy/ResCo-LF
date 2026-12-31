"""Four real attempts per branch, changing only the LF selection cap.

The budget is applied at compilation and validation. Diagnostics and proposal
generation keep their original budgets. B=5 is never submitted here.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import nullcontext
from dataclasses import replace
from datetime import datetime
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import traceback
from uuid import uuid4

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO))
from beta_gamma_analyze import run as shared
from beta_gamma_analyze.run import archive, read, write, digest

BUDGETS = (1, 3, 7, 9)
TASKS = ("Yelp", "AGnews", "IMDb", "tripadvisor", "Youtube_Collusion_Scam", "EDOS",
         "huffpost_4", "sentube_en", "rotten_tomatoes", "SMS", "YouTube", "cmsb_en")
ATTEMPTS = 4
PROPOSALS = 5
MODEL = "deepseek-v4-pro"


def prepare(budgets, names):
    for b in budgets:
        root = HERE / f"B{b}"
        root.mkdir(exist_ok=True)
        info = dict(max_lf_changes=b, max_add_candidates=PROPOSALS, max_surgeon_targets=3,
                    beta_std=.25, gamma_conflict=.05, rounds=ATTEMPTS, model=MODEL,
                    shared="versions/v2/results/specialist_candidates.json",
                    live_expert_rounds=[2, 3, 4], allow_micro_repair=True)
        config = root / "config.json"
        if config.exists():
            if read(config) != info:
                raise ValueError(f"Changed configuration: {config}")
        else:
            write(config, info)
        for name in names:
            base = archive(name) / "versions"
            settings = read(base / "v2/results/decision.json")["config"]
            expert = read(base / "v2/results/specialist_candidates.json")
            if (not expert["candidates"] or expert["errors"] or settings["max_lf_changes"] != PROPOSALS
                    or settings["acceptance_epsilon"] != .01 or not settings["enable_specialists"]
                    or not settings["enable_overfit_guard"] or not settings["enable_compiler"]):
                raise ValueError(f"Unexpected control settings for {name}")
            target = root / name / "versions/v1/lfs.py"
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                shutil.copyfile(base / "v1/lfs.py", target)
            if digest(target) != digest(base / "v1/lfs.py"):
                raise ValueError(f"Initial rule mismatch: {target}")


def graph_for_b(workflow):
    distill = workflow.distill_residuals_node
    propose = workflow.synthesize_specialists_node
    compile_pool = workflow.compile_candidates_node
    persist = workflow.persist_iteration_node

    def proposal_state(state):
        # The original CLI uses one flag for three budgets. Limit its override
        # to these two nodes, without changing the actual graph state.
        return dict(state, settings=replace(state["settings"], max_lf_changes=PROPOSALS))

    def diagnostics(state):
        return distill(proposal_state(state))

    def experts(state):
        if state["round_index"] == 1:
            return shared.shared_or_live(state)
        return propose(proposal_state(state))

    def select(state):
        result = compile_pool(state)
        report = result["compile_out"]["report"]
        b = state["settings"].max_lf_changes
        report.update(beta_std=.25, gamma_conflict=.05, max_lf_changes=b,
                      max_add_candidates=PROPOSALS, max_surgeon_targets=3)
        if report["n_selected"] > b:
            raise ValueError("Selection cap exceeded")
        # Preserve the standard micro-repair route, even for shared candidates.
        return result

    def save(state):
        folder = state["folder"]
        heavy = folder.name in {"IMDb", "AGnews", "Yelp", "tripadvisor"}
        with shared.HEAVY_IO if heavy else nullcontext():
            result = persist(state)
        print("DECISION", folder.parent.name, folder.name, state["next_version"], flush=True)
        return result

    workflow.distill_residuals_node = diagnostics
    workflow.synthesize_specialists_node = experts
    workflow.compile_candidates_node = select
    workflow.persist_iteration_node = save
    try:
        return workflow.build_workflow()
    finally:
        workflow.distill_residuals_node = distill
        workflow.synthesize_specialists_node = propose
        workflow.compile_candidates_node = compile_pool
        workflow.persist_iteration_node = persist


def run_branch(b, name, graph, tools, config, local_first=False):
    folder = HERE / f"B{b}" / name
    initial = read(archive(name) / "versions/v2/results/decision.json")["config"]
    cfg = config(**dict(initial, max_lf_changes=b, rejection_patience=ATTEMPTS))
    version, rejected, steps = shared.history(folder, cfg)
    if local_first and (steps or (folder / "versions/v2").exists()):
        return
    if len(steps) < ATTEMPTS:
        run_id = datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid4().hex[:8]
        unfinished = folder / "versions" / f"v{len(steps)+2}"
        if unfinished.exists():
            if (unfinished.resolve().parent != folder.resolve() / "versions"
                    or unfinished.is_symlink() or folder.resolve().parent != HERE / f"B{b}"):
                raise ValueError(unfinished)
            unfinished.rename(folder / f"interrupted_{unfinished.name}_{run_id}")
        timing = tools["records"].WorkflowTiming(folder, run_id, version)
        state = dict(folder=folder, tools=tools, settings=cfg, run_id=run_id, timing=timing,
                     rounds=1 if local_first else ATTEMPTS, round_index=len(steps), current_version=version,
                     rejected_candidates=rejected)
        print("START", b, name, version, len(steps), flush=True)
        status = "失败"
        try:
            if local_first:
                result = graph.invoke(state, {"recursion_limit": 58}, interrupt_before=["micro_repair"])
                if result.get("route_status") == "micro_repair":
                    print("PENDING REPAIR", b, name, flush=True)
                    status = "等待微修"
                    return
            else:
                graph.invoke(state, {"recursion_limit": 58})
            status = "完成"
        finally:
            timing.finish_run(status)
        version, rejected, steps = shared.history(folder, cfg)
    if local_first and len(steps) == 1:
        return
    if len(steps) != ATTEMPTS:
        raise ValueError(f"Incomplete: {folder}")
    write(folder / "retained.json", dict(dataset=name, version=version, attempts=len(steps),
          accepted=sum(d["accepted"] for d in steps), model=MODEL, max_lf_changes=b))
    print("DONE", b, name, version, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budgets", nargs="+", type=int, choices=BUDGETS, default=BUDGETS)
    parser.add_argument("--datasets", nargs="+", choices=TASKS, default=TASKS)
    parser.add_argument("--jobs", type=int, default=12)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--prepare", action="store_true", help="Only validate controls and initialize branches")
    parser.add_argument("--local-first", action="store_true",
                        help="Run the shared first round offline, pausing before any model calls")
    args = parser.parse_args()
    if args.jobs < 1 or args.workers < 0:
        parser.error("Invalid worker count")
    names, budgets = list(dict.fromkeys(args.datasets)), list(dict.fromkeys(args.budgets))
    prepare(budgets, names)
    pending = [(b, n) for b in budgets for n in names
               if not (HERE / f"B{b}" / n / "retained.json").exists()]
    print("Pending branches:", len(pending), flush=True)
    if args.prepare or not pending:
        return
    from core import workflow, llm
    from beta_gamma_analyze.vote_workers import accelerate
    from more_data_benchmark.datasets import stage_splits
    if args.local_first:
        def offline(*args, **kwargs):
            raise RuntimeError("Model calls disabled during local first round")
        workflow.call_llm = llm.call_llm = offline
        workflow.micro_repair_node = workflow.synthesize_specialists_node = offline
    else:
        llm.check_config(HERE)
        if os.environ["DEEPSEEK_MODEL"] != MODEL:
            raise ValueError(f"Expected the paired study's model: {MODEL}")
    graph = graph_for_b(workflow)
    datasets, failed = {}, []
    with TemporaryDirectory(prefix="splits_", dir=HERE) as tmp:
        data = Path(tmp)
        os.environ["RESCO_DATA_ROOT"] = tmp
        for name in dict.fromkeys(n for _, n in pending):
            if name in shared.EXTRA:
                first = HERE / f"B{budgets[0]}"
                stage_splits(name, data, archive_root=first)
                for b in budgets[1:]:
                    shutil.copyfile(data / name / "split.json", HERE / f"B{b}" / name / "split.json")
            else:
                shutil.copytree(REPO / "data" / name, data / name)
            tools = workflow.load_dataset_tools(archive(name))
            if tools["task"].DATASET != name:
                raise ValueError(name)
            runner = tools["runner"]
            splits = runner.load_data(HERE / f"B{budgets[0]}" / name)
            runner.load_data = lambda folder, fixed=splits: fixed
            runner.snorkel_aggregate = shared.serial_fit(runner.snorkel_aggregate)
            runner.run_version = shared.same_start(runner.run_version)
            datasets[name] = tools
        with accelerate(datasets, args.workers), ThreadPoolExecutor(max_workers=args.jobs) as pool:
            jobs = {pool.submit(run_branch, b, n, graph, datasets[n], workflow.ResCoConfig, args.local_first): (b, n)
                    for b, n in pending}
            for future in as_completed(jobs):
                if future.cancelled():
                    continue
                try:
                    future.result()
                except Exception as exc:
                    b, name = jobs[future]
                    failed.append((b, name))
                    print("FAILED", b, name, type(exc).__name__, str(exc), flush=True)
                    with (HERE / f"B{b}" / name / "failures.log").open("a", encoding="utf-8") as f:
                        traceback.print_exception(exc, file=f)
                    if isinstance(exc, llm.LLMAPIError) and any(
                            s in str(exc) for s in ("HTTP 40", "ConnectionError")):
                        for job in jobs:
                            job.cancel()
    if failed:
        raise SystemExit(f"Incomplete branches: {failed}")


if __name__ == "__main__":
    main()
