"""核对四组消融的源域迭代档案。只读输入，不加载模型，不请求 API。"""
import argparse
import ast
from collections import Counter
import csv
from fractions import Fraction
from functools import cache
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ablations.iterate import DATASETS, FLAGS
from benchmark.core.ast_ops import read_lfs_ast, strip_code_fence, validate_changes
from more_data_benchmark.datasets import FILES, REPO, TASKS, digest, read_json, write_json

RESPONSES = {"CoverageSynthesizer": "coverage_synthesizer", "PrecisionSurgeon": "precision_surgeon",
             "JointAgent": "joint_agent", "MicroRepair": "micro_repair"}
GROUPS = {"new": "本次迭代", "history": "已有记录"}


def require(condition, location, reason):
    if not condition:
        raise ValueError(f"{location.relative_to(REPO)} {reason}")


@cache
def inputs(name):
    """额外六项任务的数字标签会先映射为类别名，原始文件和映射后指纹均需匹配。"""
    src = REPO / "data" / name
    ref = REPO / ("more_data_benchmark" if name in TASKS else "benchmark") / name
    meta = read_json((ref if name in TASKS else src) / "split.json")
    sha = digest(ref / "versions/v1/lfs.py")
    if name in TASKS:
        spec = TASKS[name]
        require(meta["label_mapping"] == spec["labels"] == read_json(src / "label.json")
                and meta["counts"] == spec["counts"] and meta["source_csv_sha256"] == spec["csv_sha256"]
                and sha == spec["v1_sha256"], src, "任务清单不符")
    hashes = meta.get("source_csv_sha256", meta["csv_sha256"])
    files = FILES if name in TASKS else meta.get("csv_filenames", {})
    mapping = meta.get("label_mapping", {"ham": "ham", "spam": "spam"})
    labels = list(mapping)
    gold = {}
    for part in ("train", "valid", "test"):
        path = src / files.get(part, part + ".csv")
        with path.open("rb") as f:
            require(hashlib.file_digest(f, "sha256").hexdigest() == hashes[part], path, "文件哈希不符")
        if part == "valid":
            ids = {v: k for k, v in mapping.items()} | {k: k for k in labels}
            with path.open(encoding="utf-8-sig", newline="") as f:
                gold = {r["id"]: ids[r["label"]] for r in csv.DictReader(f)}
            require(len(gold) == meta["counts"][part], path, "验证集 ID 数量不符")
    return sha, meta, labels, gold


def validate_version(version, meta, labels, gold, names):
    for agg in ("Snorkel", "simple_vote"):
        m = read_json(version / agg / "metrics.json")
        require(m["lf_version"] == version.name and m["aggregator"] == agg and m["n_lfs"] == len(names)
                and all(m["data_split"][key] == meta[key] for key in ("csv_sha256", "counts"))
                and all(m[p]["n_samples"] == n for p, n in meta["counts"].items()),
                version / agg, "规则数量、聚合或数据指纹不符")
    # 只使用 valid 行重算全部类别的多数投票与 Q。全弃权或最高票平局均不猜测。
    path = version / "results/lf_votes.csv"
    confusion = {k: dict.fromkeys([*labels, "abstain"], 0) for k in labels}
    seen = set()
    allowed = {"-1", *map(str, range(len(labels)))}
    with path.open(encoding="utf-8-sig", newline="") as f:
        require(next(csv.reader(f)) == ["split", "id", *names], path, "LF 列名与源码不符")
        for row in csv.reader(line for line in f if line.startswith("valid,")):
            _, idx, *votes = row
            require(idx in gold and idx not in seen and len(votes) == len(names) and set(votes) <= allowed,
                    path, "验证集 ID 或投票列不符")
            seen.add(idx)
            counts = [votes.count(str(j)) for j in range(len(labels))]
            largest = max(counts)
            pred = labels[counts.index(largest)] if counts.count(largest) == 1 else "abstain"
            confusion[gold[idx]][pred] += 1
    require(seen == gold.keys() and confusion == m["valid"]["confusion"], path, "多数票混淆矩阵不符")
    return sum(Fraction(row[k] - sum(row[p] for p in labels if p != k), sum(row.values()))
               for k, row in confusion.items()) / len(labels)


def api_evidence(folder, d, rows, candidates, distilled):
    """按运行批次和版本匹配已返回请求，修复请求单列，原始响应只保留摘要。"""
    selected = [r for r in rows if r["运行批次"] == d["run_id"] and r["版本"] == d["candidate_version"]]
    calls, responses = [], {}
    for row in selected:
        stage, _, repair = row["阶段"].partition(" ")
        prompt, output, total = (int(row[k]) for k in ("输入Token", "输出Token", "总Token"))
        require(row["状态"] == "已返回" and min(prompt, output) > 0 and total == prompt + output
                and float(row["请求耗时（秒）"]) > 0 and repair in ("", "修复"), folder, "Token 记录不符")
        filename = RESPONSES[stage] + ("_repair" if repair else "") + "_raw.txt"
        raw = folder / filename
        exists = raw.is_file() and raw.stat().st_size > 0
        calls.append(dict(stage=row["阶段"], tokens=total, prompt=prompt, completion=output,
                          raw=filename, sha256=digest(raw) if exists else None))
        if exists:
            text = strip_code_fence(raw.read_text(encoding="utf-8-sig"))
            if not repair and (folder / (RESPONSES[stage] + "_repair_raw.txt")).is_file():
                continue
            try:
                responses[stage] = json.loads(text)
            except json.JSONDecodeError:
                require(not any(c["source_agent"] == stage for c in candidates), raw, "原始响应解析失败")
    expected = {"JointAgent"} if not d["config"]["enable_specialists"] else {"CoverageSynthesizer"}
    if d["config"]["enable_specialists"] and distilled["trigger_surgeon"]:
        expected.add("PrecisionSurgeon")
    if d["micro_repair_used"]:
        expected.add("MicroRepair")
    missing = expected - {r["阶段"] for r in selected}
    missing.update(p.name for p in folder.glob("*_raw.txt") if p.name not in {c["raw"] for c in calls})
    for c in candidates:
        stage = c["source_agent"]
        require(stage in expected, folder, "候选与专家模式不符")
        if stage in responses:
            require(any(x["target"].strip() == c["target"] and x.get("action", "add") == c["action"]
                        and (c["action"] == "delete" or strip_code_fence(x["code"]) == strip_code_fence(c["code"]))
                        for x in responses[stage]["candidates"]), folder, "候选与原始回复不符")
    return calls, sorted(missing), responses.get("MicroRepair", {}).get("code")


def gate(c, counts):
    """独立核算该新增 LF 在完整方法中是否会被训练命中门槛拦截。"""
    if c["action"] != "add":
        return False
    v, t = c["valid_hits"], c["train_hits"]
    n = counts["train"]
    return ((v > 0 and t < max(2, min(8, round(0.0008 * n))))
            or (v >= 3 and t < 6 and (t / n) / (v / counts["valid"]) < 0.15)
            or v == t == 0)


def check_attempt(path, arm, d, parent_q, candidate_q, counts, rows, old, new, funcs):
    cfg = d["config"]
    flags = dict(enable_distiller=True, enable_compiler=True, enable_specialists=True,
                 enable_multi_paradigm=True, enable_micro_repair=True, parallel_specialists=True,
                 enable_overfit_guard=True)
    flags[FLAGS[arm]] = False
    patience = 4 if arm == "no_overfit_guard" or path.parents[2].name in TASKS else 3
    require(all(cfg[k] is v for k, v in flags.items()) and cfg["max_lf_changes"] == 5
            and all(v is True for k, v in cfg.items() if k.startswith("enable_") and k != FLAGS[arm])
            and cfg["rejection_patience"] == patience and d["round"] >= 1
            and cfg["feedback_seed"] + d["round"] == 41 + int(path.parent.name[1:])
            and d["epsilon"] == cfg["acceptance_epsilon"] == .01 and d["alpha"] == 1
            and d["aggregator"] == "simple_vote" and d["split"] == "valid", path, "开关或预算不符")
    gain = candidate_q - parent_q
    cr = read_json(path / "compile_report.json")
    require(d["accepted"] is (gain > Fraction(1, 100)) and cr["passes_gate"] is d["accepted"]
            and all(d[key] == float(q) and abs(cr[report] - float(q)) < 5.01e-7
                    for key, report, q in [("parent_q", "parent_q", parent_q),
                                           ("candidate_q", "compiled_q", candidate_q), ("delta_q", "delta_q", gain)]),
            path, "验证集 Q 或验收决定不符")
    dist = read_json(path / "distilled_evidence.json")
    sp = read_json(path / "specialist_candidates.json")
    if arm == "no_residual":
        require(dist["residual_guidance_enabled"] is False and dist["sampling_mode"] == "random_full_dataset_by_class",
                path, "残差消融未生效")
    if arm == "no_set_level_selection":
        require(cr["selection_mode"] == "independent_top_b", path, "不是独立排序")
    if arm == "joint_agent":
        require(sp["mode"] == "joint_agent", path, "未使用联合智能体")
    candidates = sp["candidates"]
    calls, missing, repair = api_evidence(path, d, rows, candidates, dist)
    valid = cr["candidates"]
    filtered = sum(c["overfit_rejected"] for c in valid)
    require(cr["n_raw_valid"] == d["compiled_candidates_valid"] == len(valid)
            and cr["n_overfit_filtered"] == d["compiled_overfit_filtered"] == filtered
            and all(c["overfit_rejected"] is (cfg["enable_overfit_guard"] and gate(c, counts)) for c in valid),
            path, "命中门控不符")
    if arm == "no_overfit_guard":
        require(cr["fold_std"] == filtered == 0 and cr["fold_mean"] == cr["compiled_q"] == cr["compiled_obj"]
                and cr["parent_obj"] == cr["parent_q"] and cr["delta_obj"] == cr["delta_q"]
                and all(c["atomic_delta_obj"] == c["atomic_delta_q"] and c["overfit_reason"] is None for c in valid),
                path, "未完全移除抗过拟合约束")
    selected = [c for c in valid if c["selected"]]

    def edits(items):
        return sorted((c["action"], c["target"]) for c in items)
    require(len(selected) == d["compiled_selected"] == cr["n_selected"]
            and edits(selected) == edits(cr["selected_operations"]) == edits(validate_changes(old, new, 5)),
            path, "实际编辑与入选记录不符")
    for c in selected:
        code = repair
        if c["source_agent"] != "MicroRepair":
            raw = candidates[int(c["candidate_id"].split(":")[-1])]
            require(all(raw[k] == c[k] for k in ("action", "target", "source_agent")), path, "编辑来源不符")
            code = raw["code"]
        if c["action"] != "delete":
            require(code and ast.dump(ast.parse(strip_code_fence(code)).body[0]) == ast.dump(funcs[c["target"]]),
                    path, "实际 LF 与选中代码不符")
    return dict(version=path.parent.name, parent=d["parent_version"], accepted=d["accepted"],
                run_id=d["run_id"], round=d["round"], config=cfg, q=float(candidate_q), delta=float(gain),
                edits=len(selected), candidates=len(valid), filtered=filtered, train_conflict=cr["train_conflict"],
                would_filter=sum(gate(c, counts) for c in valid), calls=calls, missing_tokens=missing,
                stage_errors=read_json(path / "errors.json") if (path / "errors.json").exists() else [],
                specialist_errors=len(sp["errors"]), lfs_sha256=digest(path.parent / "lfs.py"))


def audit(arm, name):
    folder = REPO / arm / name
    sha, meta, labels, gold = inputs(name)
    base = folder / "versions/v1/lfs.py"
    require(digest(base) == sha, base, "初始 LF 与基线不符")
    if name in TASKS:
        require(read_json(folder / "split.json") == meta, folder, "映射后划分与基线不符")
    token_file = folder / "tokens.csv"
    rows = []
    if token_file.is_file():
        with token_file.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
    retained, attempts = "v1", []
    for idx in range(1, 6):
        version = folder / "versions" / f"v{idx}"
        code = (version / "lfs.py").read_text(encoding="utf-8-sig")
        names, funcs, _ = read_lfs_ast(code)
        q = validate_version(version, meta, labels, gold, names)
        if idx > 1:
            path = version / "results"
            d = read_json(path / "decision.json")
            require(d["parent_version"] == retained and d["candidate_version"] == version.name,
                    path, "验收链不连续")
            item = check_attempt(path, arm, d, previous, q, meta["counts"], rows, old, code, funcs)
            attempts.append(item)
            if not d["accepted"]:
                continue
        previous, old, retained = q, code, version.name
    group = "new" if arm == "no_overfit_guard" or name in TASKS else "history"
    model = None
    if (folder / "retained.json").is_file():
        decision = read_json(folder / "retained.json")
        model = decision.get("model")
        require(decision["version"] == retained and decision["attempts"] == 4
                and decision["accepted"] == sum(r["accepted"] for r in attempts), folder, "保留版不符")
    return dict(group=group, arm=arm, dataset=name, retained=retained, model=model, v1_sha256=sha,
                csv_sha256=meta["csv_sha256"], source_csv_sha256=meta.get("source_csv_sha256", meta["csv_sha256"]),
                attempts=attempts)


def totals(tasks):
    attempts = [a for t in tasks for a in t["attempts"]]
    calls = [c for a in attempts for c in a["calls"]]
    passed = sum(a["accepted"] for a in attempts)
    return dict(tasks=len(tasks), attempts=len(attempts), accepted=passed, rejected=len(attempts)-passed,
                calls=len(calls), tokens=sum(c["tokens"] for c in calls),
                stages=dict(Counter(c["stage"] for c in calls)),
                missing_tokens=sum(len(a["missing_tokens"]) for a in attempts),
                missing_raw=sum(not c["sha256"] for c in calls),
                logged_errors=sum(len(a["stage_errors"]) for a in attempts),
                specialist_errors=sum(a["specialist_errors"] for a in attempts))


def markdown(summary):
    guard = summary["no_overfit_guard"]
    lines = ["# 四组消融的源域迭代审计", "", f"已核对 **{summary['total']['tasks']} / 52** 个任务。"
             "各组使用同一任务的基线 v1，按四次尝试的先后顺序保留通过验收的版本。"
             "拒绝后沿用上次保留版本。", "",
             "| 来源 | 任务 | 尝试 | 接受 | 拒绝 | 已返回调用 | Token | 缺 Token 日志 | 缺原始回复 |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for key, name in {**GROUPS, "total": "合计"}.items():
        t = summary[key]
        lines.append(f"| {name} | {t['tasks']} | {t['attempts']} | {t['accepted']} | {t['rejected']} | "
                     f"{t['calls']} | {t['tokens']:,} | {t['missing_tokens']} | {t['missing_raw']} |")
    lines += ["", "已有记录来自前三组各 7 个旧任务。本次迭代包含这三组各 6 个新增任务和移除抗过拟合的 13 个任务。"
              "历史配置连续拒绝上限为 3，本次为 4，只汇总实际完成四次尝试的任务。", "",
              "按运行批次和候选版本匹配 tokens.csv 中的已返回调用，含微修和重试。"
              "只统计归档有据的调用，不能据此核算服务商账单。"
              "逐次明细、脚本和回复哈希见[审计数据](training_audit.json)。", "",
              "核对冻结数据文件及映射后指纹、各版本两套聚合的输入和规则数。"
              "从开发集投票逐行重算多数票、混淆矩阵和类别均衡 Q，只有增量严格大于 0.01 才验收。"
              "按源码核对每轮最多 5 项改动和候选来源。", "",
              "移除抗过拟合时，核对训练集命中拦截为零、折间波动惩罚为零、每个候选和整组的优化分数均等于 Q 或其增量。"
              f"已核对 {guard['attempts']} 轮，{guard['with_conflicts']} 轮记录到非零训练冲突率。"
              f"按基线命中门槛回算有 {guard['would_filter']} 个候选符合拦截条件，实际拦截 {guard['filtered']} 个。", "",
              "| 实验 | 源任务 | 来源 | 保留版 | 接受 | 调用 | Token |", "|---|---|---|---|---:|---:|---:|"]
    for task in summary["tasks"]:
        t = totals([task])
        arm, name = task["arm"], task["dataset"]
        lines.append(f"| {arm} | [{name}](../{arm}/{name}/report.md) | {GROUPS[task['group']]} | "
                     f"{task['retained']} | {t['accepted']} | {t['calls']} | {t['tokens']:,} |")
    if summary["total"]["logged_errors"]:
        lines += ["", "## 运行中记录的异常", ""]
        for task in summary["tasks"]:
            for attempt in task["attempts"]:
                for error in attempt["stage_errors"]:
                    target = f"{task['arm']}/{task['dataset']}/versions/{attempt['version']}/results"
                    detail = "微修响应未采用，按原流程使用此前已编译的候选。" if error["stage"] == "MicroRepair" else ""
                    status = "接受" if attempt["accepted"] else "拒绝"
                    lines.append(f"- [{target}](../{target}/errors.json) 的 {error['stage']} 记录了 "
                                 f"{error['error'].split(':')[0]}。{detail}本轮 ΔQ 为 "
                                 f"{attempt['delta']:+.6f}，验收结果为{status}。")
    if summary["pending"]:
        lines += ["", "待完成的任务", ""] + ["- " + task for task in summary["pending"]]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ready", action="store_true", help="只审计已完成四次尝试的任务")
    parser.add_argument("--check", action="store_true", help="只检查，保留现有报告")
    args = parser.parse_args()
    if (len(set(DATASETS)) != len(DATASETS) or set(DATASETS) !=
            {"IMDb", "AGnews", "Yelp", "EDOS", "SMS", "YouTube", "Youtube_Collusion_Scam",
             "tripadvisor", "job_scams", "sentube_en", "huffpost_4", "rotten_tomatoes", "cmsb_en"}
            or set(FLAGS) != {"no_residual", "joint_agent", "no_set_level_selection", "no_overfit_guard"}):
        raise ValueError("审计范围须覆盖四组消融和 13 个源任务")
    tasks, pending = [], []
    for arm in FLAGS:
        for name in DATASETS:
            if not (REPO / arm / name / "versions/v5/results/decision.json").is_file():
                pending.append(f"{arm}/{name}")
                continue
            tasks.append(audit(arm, name))
            print(arm, name, tasks[-1]["retained"], flush=True)
    summary = {k: totals([t for t in tasks if t["group"] == k]) for k in GROUPS}
    summary["total"] = totals(tasks)
    guard = [a for t in tasks if t["arm"] == "no_overfit_guard" for a in t["attempts"]]
    summary["no_overfit_guard"] = dict(attempts=len(guard), with_conflicts=sum(a["train_conflict"] > 0 for a in guard),
                                       would_filter=sum(a["would_filter"] for a in guard),
                                       filtered=sum(a["filtered"] for a in guard))
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    summary.update(tasks=tasks, pending=pending)
    if pending and not args.ready:
        raise SystemExit("未完成四轮的任务 " + ", ".join(pending))
    if not args.check:
        write_json(HERE / "training_audit.json", summary)
        (HERE / "training_audit.md").write_text(markdown(summary), encoding="utf-8", newline="")
    if summary["total"]["missing_tokens"] or summary["total"]["missing_raw"]:
        raise SystemExit("调用或原始响应不完整，请查阅审计记录")


if __name__ == "__main__":
    main()
