"""用每组前四次尝试后的保留版训练本域 TF-IDF + LR，并汇总弱标签和下游成绩。"""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import csv
from importlib import import_module
import os
from pathlib import Path
from statistics import fmean
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from more_data_benchmark.datasets import TASKS, digest, read_json, stage_splits, write_json

ARMS = ("no_residual", "no_set_level_selection", "joint_agent", "no_overfit_guard")
DATASETS = ("SMS", "YouTube", "IMDb", "Yelp", "AGnews", "EDOS", "Youtube_Collusion_Scam", *TASKS)
AGGS = ("simple_vote", "Snorkel")
METRICS = ("coverage", "weak_f1", "weak_accuracy", "covered_accuracy", "lr_f1", "lr_accuracy")


def retained(folder):
    """沿开发集验收链取四轮保留版，即使 v5 被拒绝也不回看测试集。"""
    current, accepted = "v1", 0
    for idx in range(2, 6):
        path = folder / f"versions/v{idx}/results/decision.json"
        if not path.is_file():
            return None
        decision = read_json(path)
        if (decision["parent_version"] != current or decision["candidate_version"] != f"v{idx}"
                or decision["split"] != "valid" or decision["aggregator"] != "simple_vote"
                or not isinstance(decision["accepted"], bool)):
            raise ValueError(f"{path} 四轮验收链不一致")
        if decision["accepted"]:
            current = f"v{idx}"
            accepted += 1
    return folder / "versions" / current, accepted


def inputs(version, agg):
    """核验本域训练器记录的相对路径，包括 YCS 的 validation.csv。"""
    task = version.parents[1]
    split = task / "split.json" if task.name in TASKS else REPO / "data" / task.name / "split.json"
    meta = read_json(split)
    weak = read_json(version / agg / "metrics.json")
    if (weak["lf_version"] != version.name or weak["aggregator"] != agg
            or weak["data_split"]["csv_sha256"] != meta["csv_sha256"]
            or weak["data_split"]["counts"] != meta["counts"]):
        raise ValueError(f"{version / agg} 弱标签与保留版本或数据划分不符")
    if task.name in TASKS and (meta["source_csv_sha256"] != TASKS[task.name]["csv_sha256"]
                               or meta["label_mapping"] != TASKS[task.name]["labels"]):
        raise ValueError(f"{task} 划分或类别顺序不符")
    files = [version / "lfs.py", version / agg / "metrics.json", version / agg / "weak_labels.csv"]
    hashes = {p.relative_to(task).as_posix(): digest(p) for p in files}
    hashes["data/split.json"] = digest(split)
    names = meta.get("csv_filenames", {})
    for key, sha in meta["csv_sha256"].items():
        name = names.get(key, f"{key}.csv")
        hashes[f"data/{name}"] = sha
    return weak, hashes


def cached(version, agg, weak, hashes):
    output = version / agg / "tfidf_lr_results"
    path = output / "metrics.json"
    if not path.is_file():
        return None
    lr = read_json(path)
    if (lr["lf_version"] != version.name or lr["aggregator"] != agg
            or lr["input_sha256"] != hashes or lr["train"]["used"] != weak["train"]["n_labeled"]):
        raise ValueError(f"{path} 与当前上游不符，拒绝覆盖已有实验")
    if not (output / "report.md").is_file():
        return None
    if lr.get("status") == "skipped_single_class":
        return lr
    if not all((output / f"{s}_predictions.csv").is_file() for s in ("valid", "test")):
        return None
    if (lr.get("status", "completed") != "completed"
            or any(lr[s]["n_samples"] != weak[s]["n_samples"] for s in ("valid", "test"))):
        raise ValueError(f"{path} 下游训练状态或预测条数不符")
    return lr


def fit(trainer, version, agg, data, meta, weak, hashes):
    """沿用任务原有向量化、选参和分类器。原训练器完成 ID 与正文核验后才处理缺类。"""
    output = version / agg / "tfidf_lr_results"
    try:
        lr = trainer.train_model(version, agg, data, meta)
    except ValueError as exc:
        if not str(exc).startswith("非弃权训练弱标签必须"):
            raise
        with (version / agg / "weak_labels.csv").open(encoding="utf-8-sig", newline="") as f:
            counts = Counter(row["weak_label"] for row in csv.DictReader(f) if row["split"] == "train")
        used = sum(counts[key] for key in trainer.CLASS_NAMES)
        titles = getattr(trainer, "CLASS_TITLES", trainer.CLASS_NAMES)
        missing = [title for key, title in zip(trainer.CLASS_NAMES, titles) if not counts[key]]
        if not missing or used != weak["train"]["n_labeled"]:
            raise
        reason = f"非弃权训练弱标签缺少{'、'.join(missing)}类，跳过训练。"
        lr = dict(status="skipped_single_class", reason=reason, lf_version=version.name,
                  aggregator=agg, model="tfidf_logistic_regression", input_sha256=hashes,
                  train=dict(total=len(data["train"]), used=used, abstained_removed=counts["abstain"],
                             **{key: counts[key] for key in trainer.CLASS_NAMES}))
        output.mkdir(exist_ok=True)
        (output / "report.md").write_text(f"# {version.name} / {agg} / TF-IDF + LR\n\n{reason}\n",
                                         encoding="utf-8")
    else:
        if lr["input_sha256"] != hashes:
            raise ValueError(f"{output} 输入文件已变化")
        lr["status"] = "completed"
    if "source_csv_sha256" in meta:
        lr.update(source_csv_sha256=meta["source_csv_sha256"], label_mapping=meta["label_mapping"])
    write_json(output / "metrics.json", lr)


def train_task(folder):
    version, _ = retained(folder)
    work = {}
    for agg in AGGS:
        weak, hashes = inputs(version, agg)
        if cached(version, agg, weak, hashes) is None:
            work[agg] = weak, hashes
    if not work:
        return
    for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ[var] = "1"
    # 每个任务运行在独立进程中，隔离数据根目录和通用训练器的模块级任务路径。
    with TemporaryDirectory(prefix="resco_domain_") as temp:
        if folder.name in TASKS:
            os.environ["RESCO_DATA_ROOT"] = temp
            meta = stage_splits(folder.name, Path(temp), archive_root=folder.parent)
        else:
            os.environ["RESCO_DATA_ROOT"] = str(REPO / "data")
            meta = read_json(REPO / "data" / folder.name / "split.json")
        trainer = import_module(f"{folder.parent.name}.{folder.name}.tools.train_logistic")
        trainer.TASK_DIR = folder
        trainer.BENCHMARK_DIR = folder  # SMS 的路径常量名称
        data = trainer.load_data(folder)
        for agg, (weak, hashes) in work.items():
            print(folder.relative_to(REPO), version.name, agg, flush=True)
            fit(trainer, version, agg, data, meta, weak, hashes)


def collect(folder):
    selected = retained(folder)
    if selected is None:
        return None
    version, accepted = selected
    aggs = {}
    for agg in AGGS:
        weak, hashes = inputs(version, agg)
        lr = cached(version, agg, weak, hashes)
        if lr is None:
            return None
        test = weak["test"]
        scores = lr.get("test", {})
        aggs[agg] = dict(status=lr.get("status", "completed"), reason=lr.get("reason"),
                         coverage=test["coverage"], weak_f1=test["all_samples"]["macro_f1"],
                         weak_accuracy=test["all_samples"]["accuracy"],
                         covered_accuracy=test["covered_only"]["accuracy"] if test["n_labeled"] else None,
                         lr_f1=scores.get("macro_f1"), lr_accuracy=scores.get("accuracy"),
                         train_used=lr["train"]["used"], train_total=lr["train"]["total"])
    return dict(version=version.name, accepted=accepted, n_lfs=weak["n_lfs"],
                lf_sha256=hashes[f"versions/{version.name}/lfs.py"], aggregators=aggs)


def summary(root):
    tasks = {d: info for d in DATASETS if (info := collect(root / d))}
    pending = [d for d in DATASETS if d not in tasks]
    result = dict(arm=root.name, attempts=4, tasks=tasks, pending=pending, averages={})
    lines = [f"# {root.name} 四轮本域结果", "",
             "每轮依据开发集简单多数票的净收益验收。两种聚合方式共用四轮后的保留版。"
             "覆盖率按非弃权输出计，全量 Macro-F1 和准确率计入弃权。"
             "仅使用训练集非弃权弱标签拟合 TF-IDF 和逻辑回归，按验证集选 C。"
             "缺类时跳过下游训练，均值按有结果的任务等权计算。", ""]
    if pending:
        lines += ["尚未汇总的任务包括 " + "、".join(pending) + "。", ""]
    for agg in AGGS:
        lines += [f"## {agg}", "",
                  "| 任务 | 保留版 | LF 数 | 覆盖率 | 弱标签 F1 | 弱标签准确率 | 已覆盖准确率 | LR F1 | LR 准确率 | LR 训练量 | 备注 |",
                  "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
        values = {key: [] for key in METRICS}
        for name, rec in tasks.items():
            row = rec["aggregators"][agg]
            base = f"{name}/versions/{rec['version']}/{agg}"
            cells = [f"[{name}]({base}/report.md)", rec["version"], str(rec["n_lfs"])]
            for key in METRICS:
                val = row[key]
                cells.append("—" if val is None else f"{val:.2%}")
                if val is not None:
                    values[key].append(val)
            cells.extend([f"[{row['train_used']} / {row['train_total']}]({base}/tfidf_lr_results/report.md)",
                          row["reason"] or "—"])
            lines.append("| " + " | ".join(cells) + " |")
        means = {k: fmean(v) if v else None for k, v in values.items()}
        sizes = {k: len(v) for k, v in values.items()}
        result["averages"][agg] = {**means, "counts": sizes}
        avg = ["**均值**", "—", "—", *["—" if x is None else f"{x:.2%}" for x in means.values()],
               "—", f"弱标签 {len(tasks)} 项，LR {sizes['lr_f1']} 项"]
        lines += ["| " + " | ".join(avg) + " |", ""]
    write_json(root / "domain_summary.json", result)
    (root / "domain_summary.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{root.name} 本域汇总 {len(tasks)}/{len(DATASETS)} 项", flush=True)
    return pending


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arm", nargs="+", choices=ARMS, default=ARMS)
    parser.add_argument("--dataset", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--only-report", action="store_true", help="仅核验与汇总现有文件")
    parser.add_argument("--ready-only", action="store_true", help="允许尚未完成四次尝试的任务暂缺")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs 必须为正")
    roots = [REPO / arm for arm in dict.fromkeys(args.arm)]
    names = list(dict.fromkeys(args.dataset))
    if not all(root.is_dir() for root in roots):
        parser.error("请先建立各实验目录")
    failures = []
    # Source iteration can finish while this invocation fits the first few classifiers.
    # Only require results for sources that were ready when the batch was created.
    ready = [root / name for root in roots for name in names if retained(root / name)]
    if not args.only_report:
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            jobs = {pool.submit(train_task, folder): folder for folder in ready}
            for job in as_completed(jobs):
                try:
                    job.result()
                except Exception as exc:
                    failures.append(f"{jobs[job]} {type(exc).__name__} {exc}")
                    print(failures[-1], file=sys.stderr, flush=True)
    for root in roots:
        pending = summary(root)
        for name in names:
            if name in pending and (not args.ready_only or root / name in ready):
                failures.append(f"{root / name} 尚未完成")
    if failures:
        raise SystemExit("\n".join(failures))


if __name__ == "__main__":
    main()
