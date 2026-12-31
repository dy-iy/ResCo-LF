"""按测试 ID 复算多数票变化，另用固定随机子集控制两个归档实验的 LF 数量。"""

import csv
from itertools import permutations
from math import isclose
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ablations.compare import records, verify_predictions
from ablations.transfer import DIRECTIONS, REPO, inspect, output_dir, read_json, retained, write_json

import numpy as np

ARMS = ("full", "no_overfit_guard")
SEED, REPEATS = 42, 1000
EVENTS = ("newly_labeled", "newly_abstained", "changed_label")
SCORES = ("weak_f1", "coverage", "covered_accuracy", "lr_f1")


def make_draws(reports):
    """只读取源版本的标识和列数。来自同一源的各个目标共用每次抽中的列号。"""
    plan = {}
    for key, (_, src, _) in DIRECTIONS.items():
        info = {a: reports[a]["directions"][key] for a in ARMS}
        identity = {a: (info[a]["source_sha256"], info[a]["n_lfs"]) for a in ARMS}
        if src in plan and identity != plan[src]:
            raise ValueError(f"{src} 冻结脚本未跨目标复用")
        plan[src] = identity
    draws = {}
    for i, src in enumerate(sorted(plan)):
        rng = np.random.Generator(np.random.PCG64([SEED, i]))
        size = min(n for _, n in plan[src].values())
        for arm, (_, n) in plan[src].items():
            draws[src, arm] = (None if n == size else
                               [rng.choice(n, size, replace=False) for _ in range(REPEATS)])
    return draws


def majority(votes, k):
    counts = np.stack([(votes == i).sum(axis=1) for i in range(k)])
    result = counts.argmax(axis=0)
    result[(counts == counts.max(axis=0)).sum(axis=0) != 1] = -1
    return result


def macro_f1(pred, y, k):
    tp = np.bincount(y[pred == y], minlength=k)
    denom = np.bincount(y, minlength=k) + np.bincount(pred[pred >= 0], minlength=k)
    return float(np.mean(2 * tp / denom))


def load_arm(arm, key, expected, columns):
    group, src, target = DIRECTIONS[key]
    folder = output_dir(arm) / group / key
    result = inspect(arm, key, retained(arm, src), folder)
    if result != expected or result != read_json(folder / "summary.json"):
        raise ValueError(f"{folder} 实验记录与汇总不一致")
    verify_predictions(folder, result)
    mapping = read_json(folder / "config.json")["labels"]
    labels = [mapping[str(i)] for i in range(len(mapping))]
    gold = {r["id"]: mapping.get(r["label"], r["label"])
            for r in records(REPO / "data" / target / "test.csv")}
    y = np.array([labels.index(v) for v in gold.values()])
    version = folder / "versions/v1"
    with (version / "results/lf_votes.csv").open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        names = next(reader)[2:]
        if names != columns.setdefault((arm, src), names):
            raise ValueError(f"{src} 的投票列顺序不一致")
        matrix = {}
        for split, rid, *row in reader:
            if split == "test":
                if rid in matrix:
                    raise ValueError(f"{folder} 重复 ID {rid}")
                matrix[rid] = row
    if matrix.keys() != gold.keys():
        raise ValueError(f"{folder} 测试集 ID 不一致")
    votes = np.asarray([matrix[rid] for rid in gold], dtype=int)
    if votes.min() < -1 or votes.max() >= len(labels):
        raise ValueError(f"{folder} 投票越界")
    scores = result["aggregators"]["simple_vote"]
    p = majority(votes, len(labels))
    if (scores["lr_status"] != "completed"
            or not isclose(macro_f1(p, y, len(labels)), scores["weak_f1"], abs_tol=1e-12)):
        raise ValueError(f"{folder} LR 缺失或全量 F1 复算不一致")
    details = {m: scores[m] for m in (*SCORES, "n_lfs", "lr_training_counts", "lr_predicted_counts")}
    details["weak_confusion"] = read_json(version / "simple_vote/metrics.json")["test"]["confusion"]
    lr = read_json(version / "simple_vote/tfidf_lr_results/metrics.json")
    details["lr_confusion"] = lr["test"]["confusion_matrix"]
    return labels, y, votes, p, details


def decompose(a, b, y, k):
    """将整个测试集的 F1 差按三组互斥变化的全部六种替换顺序分摊。"""
    changes = [(a < 0) & (b >= 0), (a >= 0) & (b < 0), (a >= 0) & (b >= 0) & (a != b)]
    effects = np.zeros(len(changes))
    for order in permutations(range(len(changes))):
        p, score = a.copy(), macro_f1(a, y, k)
        for i in order:
            p[changes[i]] = b[changes[i]]
            new = macro_f1(p, y, k)
            effects[i] += (new - score) / 6
            score = new
    if not isclose(effects.sum(), macro_f1(b, y, k) - macro_f1(a, y, k), abs_tol=1e-12):
        raise ValueError("F1 分解不闭合")
    matrix = np.zeros((3, 3), dtype=int)
    states = tuple(np.where(p < 0, 0, np.where(p == y, 1, 2)) for p in (a, b))
    np.add.at(matrix, states, 1)
    return matrix.tolist(), dict(zip(EVENTS, effects.tolist()))


def summarize_draws(scores):
    diff = scores[1] - scores[0]
    return dict(full=float(scores[0].mean()), no_overfit_guard=float(scores[1].mean()),
                delta=float(diff.mean()), delta_sd=float(diff.std()),
                delta_quantiles_025_50_975=np.quantile(diff, [.025, .5, .975]).tolist())


def summarize(rows, trials, keys):
    result = {"n": len(keys), "directions": list(keys)}
    for m in SCORES:
        values = np.array([[rows[key][arm][m] for key in keys] for arm in ARMS])
        delta = values[1] - values[0]
        result[m] = dict(full=float(values[0].mean()), no_overfit_guard=float(values[1].mean()),
                         delta=float(delta.mean()), wins=int(sum(delta > 1e-10)),
                         ties=int(sum(abs(delta) <= 1e-10)), losses=int(sum(delta < -1e-10)))
    result["pooled_transitions"] = np.sum([rows[key]["transitions"] for key in keys], axis=0).tolist()
    result["f1_contributions"] = {m: float(np.mean([rows[key]["f1_contributions"][m] for key in keys]))
                                  for m in EVENTS}
    result["matched_count_f1"] = summarize_draws(np.mean([trials[key] for key in keys], axis=0))
    return result


def main():
    reports = {a: read_json(output_dir(a) / "summary.json") for a in ARMS}
    if len(DIRECTIONS) != 14 or any(r["missing"] or set(r["directions"]) != set(DIRECTIONS)
                                    for r in reports.values()):
        raise ValueError("需要两个实验的全部 14 个方向")
    draws = make_draws(reports)
    rows, trials, columns = {}, {}, {}
    for key, (_, src, _) in DIRECTIONS.items():
        pair = [load_arm(a, key, reports[a]["directions"][key], columns) for a in ARMS]
        labels, y = pair[0][:2]
        if pair[1][0] != labels or not np.array_equal(pair[1][1], y):
            raise ValueError(f"{key} 同一测试集的类别或标签不匹配")
        transitions, effects = decompose(pair[0][3], pair[1][3], y, len(labels))
        row = rows[key] = dict(source=src, labels=labels, transitions=transitions,
                               f1_contributions=effects, retained_lfs=min(p[2].shape[1] for p in pair))
        scores = trials[key] = np.empty((2, REPEATS))
        for idx, (arm, (_, _, votes, _, details)) in enumerate(zip(ARMS, pair)):
            row[arm] = details
            if draws[src, arm] is None:
                scores[idx].fill(details["weak_f1"])
            else:
                for j, cols in enumerate(draws[src, arm]):
                    scores[idx, j] = macro_f1(majority(votes[:, cols], len(labels)), y, len(labels))
        row["matched_count_f1"] = summarize_draws(scores)
        print(key, "matched delta", f"{row['matched_count_f1']['delta']:+.4%}", flush=True)
    all_pairs = summarize(rows, trials, list(rows))
    for m in SCORES:
        for arm in ARMS:
            if not isclose(all_pairs[m][arm], reports[arm]["means"]["simple_vote"]["all"][m], abs_tol=1e-12):
                raise ValueError(f"{arm} {m} 均值与归档不符")
    common = read_json(HERE / "comparison.json")["simple_vote"]["common_lr"]
    if set(common) != set(rows) - {"YCS_to_JobScams"}:
        raise ValueError("五臂主表配对方向已变化，请重新核对")
    result = dict(
        notes=dict(
            scope="多数票。差值为移除抗过拟合减完整方法。指标及其差值用 0–1 比例表示，方向等权。",
            lr="两臂均可训练全部14个方向。去掉 YouTube→SMS 的13方向与五臂主表去掉 YCS→JobScams 的13方向不同。单类预测计入结果。",
            transitions="行是完整方法，列是移除抗过拟合，均按弃权、正确、错误排序。汇总为各方向样本数之和。LR 混淆矩阵按 labels 顺序，行是真值。",
            decomposition="新增输出、撤回输出、共同输出中的改票。计算逐组替换预测后全量 Macro-F1 的边际变化，平均六种顺序。仅解释已观察到的预测变化，不能分离生成随机性。",
            sampling="按源任务取两个保留集合中较小的 LF 条数。较大集合均匀无放回抽取，较小集合固定，同量时均固定。每次两个 YouTube 方向共用同一源规则子集。仅重算弱标签，未重新训练 LR。",
            spread="每次先取各方向均值。标准差及分位数描述固定档案的子集抽样波动，不代表独立生成的置信区间。"),
        sampling=dict(seed=SEED, repeats=REPEATS, rng="numpy PCG64([seed, sorted_source_index])",
                      sources=sorted(set(src for _, src, _ in DIRECTIONS.values()))),
        all_directions=all_pairs,
        without_youtube_to_sms=summarize(rows, trials, [k for k in rows if k != "YouTube_to_SMS"]),
        five_arm_common=summarize(rows, trials, common),
        directions=rows)
    write_json(HERE / "guard_effects.json", result)
    print("All matched LF counts", all_pairs["matched_count_f1"])


if __name__ == "__main__":
    main()
