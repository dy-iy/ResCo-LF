"""把四轮迭代后保留的规则原样迁回旧域，复用正向实验的两种聚合和下游模型。"""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from importlib import import_module
import os
from pathlib import Path
import re
from runpy import run_path
import shutil
import sys

sys.dont_write_bytecode = True
for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"

import numpy as np

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parents[1]))
sys.path.insert(0, str(OUT.parent / "forward"))

from more_data_benchmark.datasets import ROOT, TASKS, digest, write_json
from more_data_benchmark.reports import check_task, generate_report as check_iterations
from transfer.reverse.reverse_data import load_reverse_target
from evaluate import write_csv
from tools.runner import AGGREGATORS, aggregate, evaluate_predictions, render_report, transfer_quality


def freeze(dataset, retained, labels, folder):
    task = TASKS[dataset]
    version, target = retained["version"], task["reverse_target"]
    src = ROOT / dataset / "versions" / version / "lfs.py"
    dest = folder / "versions/v1/lfs.py"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        shutil.copyfile(src, dest)
    if digest(dest) != retained["sha256"] or digest(src) != retained["sha256"]:
        raise ValueError(f"{dest} 与本域保留版不符，请核对冻结文件")
    runner = import_module(f"benchmark.{target}.tools.runner")
    lfs = runner.load_lfs(dest)
    if runner.CARDINALITY != len(labels) or len(lfs) != retained["n_lfs"]:
        raise ValueError(f"{dataset} 规则或类别数不符")
    direction = (folder.name.replace("_to_", " → ").replace("RottenTomatoes", "Rotten Tomatoes")
                 .replace("JobScams", "Job Scams").replace("EDOS", "EDOS A"))
    source_dir = Path(os.path.relpath(src.parent, folder)).as_posix()
    config = {
        "experiment": folder.name, "direction": direction, "transfer_version": "v1",
        "source_dataset": dataset, "source_version": version,
        "source_lfs": f"{source_dir}/lfs.py",
        "source_lf_quality": f"{source_dir}/results/lf_quality.csv",
        "target_dataset": target, "target_reference_version": task["reference_version"],
        "target_reference_dir": f"../../../benchmark/{target}/versions/{task['reference_version']}",
        "labels": {str(i): label for i, label in enumerate(labels)}, "aggregators": list(AGGREGATORS),
    }
    write_json(folder / "config.json", config)
    meta = {**config, "source_path": config["source_lfs"], "source_exists": True,
            "source_sha256": retained["sha256"], "target_lfs_path": "versions/v1/lfs.py",
            "target_lfs_sha256": digest(dest), "matches_source": True}
    return runner, lfs, meta


@cache
def _worker_lfs(path):
    # 子进程只载入冻结脚本，不初始化 PyTorch、Snorkel 或训练器。
    return run_path(str(path))["LFS"]


def _vote_batch(batch):
    path, texts, classes = batch
    lfs = _worker_lfs(path)
    matrix = np.empty((len(texts), len(lfs)), dtype=int)
    for i, text in enumerate(texts):
        for j, lf in enumerate(lfs):
            vote = lf(text)
            if type(vote) is not int or not -1 <= vote < classes:
                raise ValueError(f"{lf.__name__} 产生无效投票")
            matrix[i, j] = vote
    return matrix


def cast_votes(version, runner, rows, lfs, jobs):
    if jobs == 1 or len(rows["train"]) < 5000:
        return {s: runner.apply_lfs(items, lfs) for s, items in rows.items()}
    votes = {}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for part, items in rows.items():
            batches = ((version / "lfs.py", [r["text"] for r in items[i:i+256]], runner.CARDINALITY)
                       for i in range(0, len(items), 256))
            # map 保留输入顺序。每个划分再用原版串行执行器核对开头和末尾。
            matrix = np.vstack(list(pool.map(_vote_batch, batches)))
            sample = runner.apply_lfs(items[:16] + items[-16:], lfs)
            if matrix.shape != (len(items), len(lfs)) or not np.array_equal(
                    sample, np.vstack((matrix[:16], matrix[-16:]))):
                raise ValueError(f"{version} {part} 并行投票与原执行器不一致")
            votes[part] = matrix
            print(f"  {part} {len(items):,} 条投票完成", flush=True)
    return votes


def weak_labels(folder, runner, lfs, meta, rows, gold, labels, split, jobs):
    from YouTube_to_SMS.tools.runner import load_source_lf_quality, save_shared_results

    version = folder / "versions/v1"
    names = [lf.__name__ for lf in lfs]
    source = load_source_lf_quality(folder, meta)
    if set(names) != set(source):
        raise ValueError(f"{folder} 与保留版质量表中的 LF 不一致")
    votes = cast_votes(version, runner, rows, lfs, jobs)
    quality = transfer_quality(runner, names, gold, votes, labels, source)
    save_shared_results(version / "results", names, rows, votes, quality, meta)
    columns = ["p_" + re.sub(r"[^a-z0-9]+", "_", name.lower()) for name in labels]
    for agg in AGGREGATORS:
        pred, probs, info, model = aggregate(runner, agg, votes, gold["valid"])
        out = version / agg
        out.mkdir(exist_ok=True)
        if model is not None:
            model.save(str(out / "snorkel_model.pkl"))
        weak = out / "weak_labels.csv"
        write_csv(weak, ["split", "id", "text", "weak_label", *columns],
                  ([s, row["id"], row["text"], labels[p] if p != -1 else "abstain",
                    *(f"{v:.6f}" for v in pr)]
                   for s in rows for row, p, pr in zip(rows[s], pred[s], probs[s], strict=True)))
        metrics = {
            "schema_version": 2, "lf_version": "v1", "aggregator": agg, "n_lfs": len(names),
            "transfer": meta, "weak_labels_sha256": digest(weak),
            "data_split": {"dataset": meta["target_dataset"], **split},
            "label_model": {**info, "probability_class_order": labels},
            **{s: runner.vote_stats(votes[s], pred[s]) for s in rows},
        }
        for s in gold:
            metrics[s].update(evaluate_predictions(gold[s], pred[s], labels))
        write_json(out / "metrics.json", metrics)
        (out / "report.md").write_text(render_report(metrics, labels), encoding="utf-8")
        t = metrics["test"]
        print(f"  {agg} coverage={t['coverage']:.2%} F1={t['all_samples']['macro_f1']:.2%}", flush=True)


def transfer(dataset, retained, only_lr, jobs):
    from tools.train_logistic import train_logistic_for_aggregator

    task = TASKS[dataset]
    folder = OUT / task["reverse_key"]
    print(f"\n{folder.name} {retained['version']} ({retained['n_lfs']} LF)", flush=True)
    rows, gold, labels, split = load_reverse_target(dataset)
    runner, lfs, meta = freeze(dataset, retained, labels, folder)
    if not only_lr:
        weak_labels(folder, runner, lfs, meta, rows, gold, labels, split, jobs)
    spec = dict(target=task["reverse_target"], sha256=retained["sha256"],
                labels=meta["labels"], target_split_sha256=split["csv_sha256"])
    version = folder / "versions/v1"
    for agg in AGGREGATORS:
        lr = train_logistic_for_aggregator(version, agg, rows, gold, labels, spec)
        # 正向训练器默认训练文件名是 train_unlabeled.csv。这里记录真实的旧域文件名。
        hashes = {k: v for k, v in lr["input_sha256"].items() if not k.startswith("data/")}
        hashes.update({f"data/{spec['target']}/{name}": split["csv_sha256"][s]
                       for s, name in split["files"].items()})
        lr["input_sha256"] = hashes
        write_json(version / agg / "tfidf_lr_results/metrics.json", lr)
        result = f"F1={lr['test']['macro_f1']:.2%}" if "test" in lr else lr["reason"]
        print(f"  {agg} LR n={lr['train']['used']} {result}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", choices=TASKS, nargs="+", default=list(TASKS))
    parser.add_argument("--jobs", type=int, default=6, help="规则投票进程数，1 使用原版串行执行器")
    stage = parser.add_mutually_exclusive_group()
    stage.add_argument("--only-lr", action="store_true", help="重用已有弱标签")
    stage.add_argument("--only-report", action="store_true", help="只校验并汇总六个方向")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("并行数必须为正")
    full_report = args.only_report or set(args.dataset) == set(TASKS)
    tasks = (check_iterations()["tasks"] if full_report
             else {name: check_task(name) for name in dict.fromkeys(args.dataset)})
    if not args.only_report:
        for dataset, task in tasks.items():
            transfer(dataset, task["retained"], args.only_lr, args.jobs)
    if full_report:
        from transfer.reverse.reverse_report import generate_report
        generate_report()
        print(f"汇总已保存到 {OUT / 'report.md'}")


if __name__ == "__main__":
    main()
