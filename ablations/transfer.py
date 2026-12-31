"""在相同四轮预算下，用各实验保留的源域 LF 运行七组双向迁移。"""

import argparse
from importlib import import_module
import os
from pathlib import Path
import shutil
import sys

sys.dont_write_bytecode = True
for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
# 直接运行时避免本文件覆盖仓库根目录的 transfer 命名空间。
if str(HERE) in sys.path:
    sys.path.remove(str(HERE))
sys.path[:0] = [str(REPO), str(REPO / "transfer/forward")]

from evaluate import FILES, digest, load_target, read_json, write_json
from more_data_benchmark.datasets import TASKS
from transfer.reverse.reverse_data import load_reverse_target
from transfer.reverse.reverse_report import AGGREGATORS, _transfer, _rule_counts
from ablations.transfer_report import write_direction, write_overview


SWITCHES = {
    "no_residual": "enable_residual_guidance",
    "no_set_level_selection": "enable_set_level_selection",
    "joint_agent": "enable_specialists",
    "no_overfit_guard": "enable_overfit_guard",
}
ARMS = ("full", *SWITCHES)
FORWARD = read_json(REPO / "transfer/forward/manifest.json")
DIRECTIONS = {
    "SMS_to_YouTube": ("forward", "SMS", "YouTube"),
    "YouTube_to_SMS": ("reverse", "YouTube", "SMS"),
}
for key, spec in FORWARD.items():
    old, new = spec["source"], spec["target"]
    if old != TASKS[new]["reverse_target"] or spec["labels"] != TASKS[new]["labels"]:
        raise ValueError(f"{key} 双向配对或标签定义不一致")
    DIRECTIONS[key] = ("forward", old, new)
    DIRECTIONS[TASKS[new]["reverse_key"]] = ("reverse", new, old)


def output_dir(arm):
    return HERE / "full_transfer" if arm == "full" else REPO / arm / "transfer"


def retained(arm, source):
    """只查前四次源验证集决策。拒绝时保持父版本，不能按版本号或测试指标选脚本。"""
    base = "more_data_benchmark" if source in TASKS else "benchmark"
    versions = REPO / (base if arm == "full" else arm) / source / "versions"
    baseline = REPO / base / source / "versions/v1/lfs.py"
    current = "v1"
    if not (versions / "v5/results/decision.json").is_file():
        return None
    if digest(versions / "v1/lfs.py") != digest(baseline):
        raise ValueError(f"{versions} 初始 LF 与完整方法不一致")
    for i in range(2, 6):
        path = versions / f"v{i}/results/decision.json"
        item = read_json(path)
        cfg = item["config"]
        if (item["parent_version"] != current or item["candidate_version"] != f"v{i}"
                or item["split"] != "valid" or item["aggregator"] != "simple_vote"
                or type(item["accepted"]) is not bool or cfg["max_lf_changes"] != 5
                or cfg["acceptance_epsilon"] != .01
                or any(cfg.get(flag, True) is not (key != arm) for key, flag in SWITCHES.items())):
            raise ValueError(f"{path} 的验收链、实验开关或预算不符")
        if item["accepted"]:
            current = item["candidate_version"]
    return versions / current


def target_split(key):
    _, source, target = DIRECTIONS[key]
    if key in FORWARD:
        spec = FORWARD[key]
        return dict(counts=spec["counts"], files=FILES, csv_sha256=spec["target_split_sha256"])
    info = read_json(REPO / "data" / target / "split.json")
    files = info.get("csv_filenames", {s: f"{s}.csv" for s in FILES})
    return dict(counts=info["counts"], files=files, csv_sha256=info["csv_sha256"])


def target_data(key):
    import numpy as np

    _, source, target = DIRECTIONS[key]
    if key in FORWARD:
        spec = FORWARD[key]
        rows, gold = load_target(spec)
        labels = tuple(spec["labels"][str(i)] for i in range(len(spec["labels"])))
        return rows, gold, labels, target_split(key)
    if source in TASKS:
        return load_reverse_target(source)
    # 沿用原 SMS ↔ YouTube 迁移的 WRENCH 校验器，训练集仅加载 ID 和正文。
    data = import_module(f"{key}.tools.data")
    if data.data_directory() != REPO / "data" / target:
        raise ValueError(f"{key} 请使用仓库冻结数据，检查 RESCO_DATA_ROOT")
    rows = data.load_data()
    labels = ("ham", "spam")
    gold = {s: np.asarray([labels.index(r.pop("label")) for r in rows[s]], dtype=int)
            for s in ("valid", "test")}
    return rows, gold, labels, target_split(key)


def freeze(arm, key, src, folder, labels):
    _, source, target = DIRECTIONS[key]
    lf = src / "lfs.py"
    frozen = folder / "versions/v1/lfs.py"
    frozen.parent.mkdir(parents=True, exist_ok=True)
    if not frozen.exists():
        shutil.copyfile(lf, frozen)
    sha = digest(lf)
    if digest(frozen) != sha:
        raise ValueError(f"{frozen} 与源版本不一致，请先归档旧方向的实验")
    task = target if source in TASKS or source == "SMS" else source
    runner = import_module(f"benchmark.{task}.tools.runner")
    lfs = runner.load_lfs(frozen)
    if runner.CARDINALITY != len(labels):
        raise ValueError(f"{key} 的源和目标类别数不同")
    rel = Path(os.path.relpath(src, folder)).as_posix()
    config = {
        "arm": arm, "experiment": key, "direction": key.replace("_to_", " → "),
        "source_dataset": source, "source_version": src.name, "attempts": 4,
        "source_lfs": f"{rel}/lfs.py", "source_lf_quality": f"{rel}/results/lf_quality.csv",
        "transfer_version": "v1", "target_dataset": target,
        "labels": {str(i): label for i, label in enumerate(labels)}, "aggregators": list(AGGREGATORS),
    }
    write_json(folder / "config.json", config)
    meta = {**config, "source_path": config["source_lfs"], "source_exists": True, "source_sha256": sha,
            "target_lfs_path": "versions/v1/lfs.py", "target_lfs_sha256": sha, "matches_source": True}
    return runner, lfs, meta


def run_direction(arm, key, src, folder, jobs):
    from transfer.reverse.run_transfer import weak_labels
    from tools.train_logistic import train_logistic_for_aggregator

    rows, gold, labels, split = target_data(key)
    runner, lfs, meta = freeze(arm, key, src, folder, labels)
    version = folder / "versions/v1"
    spec = dict(target=meta["target_dataset"], sha256=meta["source_sha256"],
                labels=meta["labels"], target_split_sha256=split["csv_sha256"])
    # 同一次投票供两类聚合使用。只在弱标阶段完整写出时才允许直接续跑 LR。
    if not all((version / agg / "metrics.json").is_file() and (version / agg / "report.md").is_file()
               for agg in AGGREGATORS):
        weak_labels(folder, runner, lfs, meta, rows, gold, labels, split, jobs)
    for agg in AGGREGATORS:
        lr = train_logistic_for_aggregator(version, agg, rows, gold, labels, spec)
        # 共享训练器默认使用新域文件名，恢复旧域 train.csv 与 YCS validation.csv 的真实路径。
        hashes = {k: v for k, v in lr["input_sha256"].items() if not k.startswith("data/")}
        hashes.update({f"data/{spec['target']}/{filename}": split["csv_sha256"][part]
                       for part, filename in split["files"].items()})
        lr["input_sha256"] = hashes
        write_json(version / agg / "tfidf_lr_results/metrics.json", lr)
        result = f"F1={lr['test']['macro_f1']:.2%}" if "test" in lr else lr["reason"]
        print(f"  {agg} LR n={lr['train']['used']} {result}", flush=True)


def inspect(arm, key, src, folder):
    """从真实弱标签和模型记录校验完成条件，恢复运行时不信任旧汇总数字。"""
    group, source, target = DIRECTIONS[key]
    config = read_json(folder / "config.json")
    version = folder / "versions/v1"
    sha = digest(src / "lfs.py")
    if (config["arm"] != arm or config["experiment"] != key or config["source_dataset"] != source
            or config["source_version"] != src.name or config["target_dataset"] != target
            or digest(version / "lfs.py") != sha or (folder / config["source_lfs"]).resolve() != src / "lfs.py"):
        raise ValueError(f"{folder} 冻结脚本或配置与源域保留版不符")
    split = target_split(key)
    for s, filename in split["files"].items():
        if digest(REPO / "data" / target / filename) != split["csv_sha256"][s]:
            raise ValueError(f"{target}/{filename} 数据已变化")
    scores = {}
    for agg in AGGREGATORS:
        path = version / agg
        row = _transfer(path, config, sha, split)
        test = read_json(path / "metrics.json")["test"]
        source_metrics = read_json(src / agg / "metrics.json")
        lr = read_json(path / "tfidf_lr_results/metrics.json")
        if (source_metrics["lf_version"] != src.name or source_metrics["n_lfs"] != row["n_lfs"]
                or source_metrics["aggregator"] != agg or sum(row["lr_training_counts"].values()) != row["train_labeled"]
                or (0 in row["lr_training_counts"].values()) != (lr["status"] == "skipped_single_class")):
            raise ValueError(f"{path} 的源指标或下游训练状态不一致")
        covered = test["covered_only"]
        row.update(covered_accuracy=covered["accuracy"],
                   covered_f1=covered["macro_f1"] if row["test_labeled"] else None,
                   lf_coverage=test["lf_coverage"], conflict_rate=test["conflict_rate"],
                   source_f1=source_metrics["test"]["all_samples"]["macro_f1"],
                   selected_c=lr.get("config", {}).get("logistic_regression", {}).get("C"))
        scores[agg] = row
    n = scores["simple_vote"]["n_lfs"]
    return dict(arm=arm, group=group, source=source, target=target, source_version=src.name,
                direction=config["direction"], source_sha256=sha, attempts=4, n_lfs=n,
                rules=_rule_counts(version, n), aggregators=scores)


def main(default_arm=None):
    parser = argparse.ArgumentParser(description=__doc__)
    if default_arm is None:
        parser.add_argument("--arm", nargs="+", choices=ARMS, default=ARMS)
    parser.add_argument("--jobs", type=int, default=4, help="方向内 LF 投票进程数，聚合与 LR 依次运行")
    parser.add_argument("--direction", nargs="+", choices=DIRECTIONS, default=list(DIRECTIONS))
    parser.add_argument("--ready", action="store_true", help="暂时跳过尚未完成四轮的源任务")
    parser.add_argument("--only-report", action="store_true", help="仅校验已完成实验并汇总，不重新拟合")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs 必须为正整数")
    failed = []
    for arm in dict.fromkeys([default_arm] if default_arm else args.arm):
        root = output_dir(arm)
        directions = {}
        for key, (group, source, target) in DIRECTIONS.items():
            folder = root / group / key
            done = (folder / "summary.json").is_file()
            if key not in args.direction and not done:
                continue
            try:
                src = retained(arm, source)
                if src is None:
                    if args.ready and not done:
                        continue
                    raise ValueError(f"{source} 尚未完成四次尝试")
                action = "校验" if done or args.only_report else "运行"
                print(f"[{arm}] {action} {key} ({src.name})", flush=True)
                if not done and not args.only_report:
                    run_direction(arm, key, src, folder, args.jobs)
                result = inspect(arm, key, src, folder)
                write_direction(folder, result)
                directions[key] = result
            except Exception as exc:
                failed.append(f"{arm}/{key}")
                print(f"{arm}/{key} 失败 {type(exc).__name__} {exc}", file=sys.stderr, flush=True)
        write_overview(root, arm, directions, DIRECTIONS)
        print(f"{arm} 已校验 {len(directions)}/{len(DIRECTIONS)} 个方向", flush=True)
    if failed:
        raise SystemExit("未完成 " + ", ".join(failed))


if __name__ == "__main__":
    main()
