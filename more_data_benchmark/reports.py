"""核对六个本域任务的四轮记录，全部通过后再生成汇总。"""

import ast
import csv
from fractions import Fraction
from math import isclose
from statistics import mean
import sys

sys.dont_write_bytecode = True

if __package__:
    from .datasets import ROOT, TASKS, digest, history, read_json, write_json
else:
    from datasets import ROOT, TASKS, digest, history, read_json, write_json


AGGREGATORS = ("simple_vote", "Snorkel")
STAGES = {"CoverageSynthesizer": "coverage_synthesizer", "PrecisionSurgeon": "precision_surgeon",
          "MicroRepair": "micro_repair"}
USAGE = ("calls", "input_tokens", "output_tokens", "total_tokens")


def _quality(confusion):
    """与 benchmark 的验收逻辑一致，比较门槛前保留精确分数。"""
    scores = []
    for label, row in confusion.items():
        support = sum(row.values())
        wrong = support - row[label] - row["abstain"]
        scores.append(Fraction(row[label] - wrong, support))
    return mean(scores)


def _version(folder, split):
    path = folder / "lfs.py"
    tree = ast.parse(path.read_text(encoding="utf-8-sig"))
    order, = [node.value for node in tree.body if isinstance(node, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == "LFS" for t in node.targets)]
    names = [item.id for item in order.elts]
    with (folder / "results/lf_votes.csv").open(encoding="utf-8-sig", newline="") as stream:
        if next(csv.reader(stream)) != ["split", "id", *names] or len(set(names)) != len(names):
            raise ValueError(f"{path} 的规则清单和投票列不一致")
    scores = {"version": folder.name, "sha256": digest(path), "n_lfs": len(names)}
    for agg in AGGREGATORS:
        source = folder / agg / "metrics.json"
        metrics = read_json(source)
        if (metrics["lf_version"] != folder.name or metrics["aggregator"] != agg
                or metrics["n_lfs"] != len(names) or metrics["data_split"] != split
                or any(metrics[s]["n_samples"] != n for s, n in split["counts"].items())):
            raise ValueError(f"{source} 的版本、聚合方式、LF 数量或划分不符")
        if agg == "simple_vote":
            q = _quality(metrics["valid"]["confusion"])
        test = metrics["test"]
        scores[agg] = dict(macro_f1=test["all_samples"]["macro_f1"], coverage=test["coverage"],
                           covered_accuracy=test["covered_only"]["accuracy"])
    return q, scores


def _sum_usage(records):
    return {key: sum(row[key] for row in records) for key in USAGE}


def _calls(results, decision, rows, trigger_surgeon):
    # 解析失败后的修复请求也消耗 Token。空回复或截断可能只有 errors.json 记录。
    errors = results / "errors.json"
    missing_text = {e["stage"] for e in read_json(errors) if e["error"].startswith("LLMResponseError:")} \
        if errors.is_file() else set()
    expected = {"CoverageSynthesizer"}
    if trigger_surgeon:
        expected.add("PrecisionSurgeon")
    if decision["micro_repair_used"]:
        expected.add("MicroRepair")
    stages = {row["阶段"] for row in rows}
    if len(stages) != len(rows) or {s.removesuffix(" 修复") for s in stages} != expected or not expected <= stages:
        raise ValueError(f"{results} 的专家调用与 tokens.csv 不匹配")
    calls = []
    for row in rows:
        stage = row["阶段"]
        base = stage.removesuffix(" 修复")
        stem = STAGES[base]
        raw = results / (stem + ("_repair" if stage != base else "") + "_raw.txt")
        prompt, output, total = (int(row[key]) for key in ("输入Token", "输出Token", "总Token"))
        if (not decision["run_id"] or row["运行批次"] != decision["run_id"] or row["状态"] != "已返回"
                or prompt < 0 or output < 0 or total <= 0 or prompt + output != total):
            raise ValueError(f"{results} 的 {stage} 调用批次或 Token 用量不符")
        present = raw.is_file() and bool(raw.read_text(encoding="utf-8-sig").strip())
        if not present and stage.replace(base, stem) not in missing_text and stage not in missing_text:
            raise ValueError(f"{raw} 缺少模型原始响应")
        calls.append(dict(stage=stage, response_sha256=digest(raw) if present else None, calls=1,
                          input_tokens=prompt, output_tokens=output, total_tokens=total))
    if not any(c["response_sha256"] for c in calls):
        raise ValueError(f"{results} 没有可核对的原始响应")
    return calls


def _attempt(folder, decision, q, rows):
    parent, candidate = decision["parent_version"], decision["candidate_version"]
    results = folder / "versions" / candidate / "results"
    gain = q[candidate] - q[parent]
    epsilon = decision["config"]["acceptance_epsilon"]
    if (decision["method"] != "ResCo-LF" or decision["aggregator"] != "simple_vote"
            or decision["epsilon"] != epsilon or decision["accepted"] is not (gain > Fraction(str(epsilon)))
            or any(decision[key] != float(value) for key, value in
                   (("parent_q", q[parent]), ("candidate_q", q[candidate]), ("delta_q", gain)))):
        raise ValueError(f"{results} 验收记录与验证集多数票不符")
    evidence = read_json(results / "distilled_evidence.json")
    compiled = read_json(results / "compile_report.json")
    selected = read_json(results / "analysis.json")["operations"]
    if (evidence["synthesizer_payload"]["version"] != parent
            or not read_json(results / "specialist_candidates.json")["candidates"]
            or not selected or len(selected) != compiled["n_selected"] or len(selected) != decision["compiled_selected"]
            or not isclose(compiled["delta_q"], float(gain), abs_tol=5.1e-7)):
        raise ValueError(f"{results} 的蒸馏、候选或编译记录不符")
    calls = _calls(results, decision, rows, evidence["trigger_surgeon"])
    return dict(parent=parent, candidate=candidate, accepted=decision["accepted"], epsilon=epsilon,
                delta_q=float(gain), selected=len(selected), run_id=decision["run_id"],
                requests=calls, usage=_sum_usage(calls))


def check_task(name):
    spec = TASKS[name]
    folder = ROOT / name
    final, decisions = history(name)
    if len(decisions) != 4:
        raise ValueError(f"{name} 有 {len(decisions)} 轮验收记录，需要 v1 后的四轮尝试")
    retained = read_json(folder / "retained.json")
    accepted = sum(d["accepted"] for d in decisions)
    if (retained["dataset"] != name or retained["version"] != final or retained["attempts"] != 4
            or retained["accepted"] != accepted or not retained["model"]):
        raise ValueError(f"{name} 的保留版或模型记录不一致")
    metadata = read_json(folder / "split.json")
    if (metadata["dataset"] != name or metadata["source_csv_sha256"] != spec["csv_sha256"]
            or metadata["counts"] != spec["counts"] or metadata["label_mapping"] != spec["labels"]):
        raise ValueError(f"{name} 目标划分与 tasks.json 不符")
    split = {k: metadata[k] for k in ("dataset", "scheme", "counts", "csv_sha256", "label_mapping")}
    q, scores = {}, {}
    for version in ("v1", "v2", "v3", "v4", "v5"):
        q[version], scores[version] = _version(folder / "versions" / version, split)
    if scores["v1"]["sha256"] != spec["v1_sha256"]:
        raise ValueError(f"{name} 的初始规则与 tasks.json 不符")
    # 续跑批次中的 round 从 1 重新计数。全局轮次以连续版本号为准。
    by_version = {d["candidate_version"]: [] for d in decisions}
    with (folder / "tokens.csv").open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            by_version[row["版本"]].append(row)
    attempts = [_attempt(folder, d, q, by_version[d["candidate_version"]]) for d in decisions]
    return dict(initial=scores["v1"], retained=scores[final], rounds=attempts, model=retained["model"],
                accepted=accepted, usage=_sum_usage([a["usage"] for a in attempts]))


def _average(tasks, agg, phase):
    scores = [task[phase][agg] for task in tasks.values()]
    return {k: mean(r[k] for r in scores) if all(r[k] is not None for r in scores) else None for k in scores[0]}


def _comparison(title, initial, retained):
    def pct(value):
        return "—" if value is None else f"{value:.2%}"

    pairs = [f"{pct(initial[key])} → {pct(retained[key])}" for key in ("macro_f1", "coverage", "covered_accuracy")]
    delta = 100 * (retained["macro_f1"] - initial["macro_f1"])
    return f"| {title} | {pairs[0]} | {delta:+.2f} | {pairs[1]} | {pairs[2]} |"


def _render(summary):
    tasks, usage = summary["tasks"], summary["usage"]
    models = "、".join(sorted({t["model"] for t in tasks.values()}))
    attempts = sum(len(t["rounds"]) for t in tasks.values())
    accepted = sum(t["accepted"] for t in tasks.values())
    lines = [
        "# 六个数据集的本域规则迭代", "",
        "每个任务从手写规则 v1 开始尝试四轮，拒绝也占一轮。只有验证集多数票的 ΔQ 严格大于当轮门槛，"
        "才用候选版替换当前保留版。测试集不参与选版。", "",
        "下表比较 v1 与最后保留版在本域测试集上的表现。全量 Macro-F1 将弃权计为漏判，"
        "输出覆盖率是给出标签的样本比例，已覆盖准确率只统计这些样本。各任务等权。[汇总数据](summary.json)",
        "", f"共运行 {attempts} 轮，接受 {accepted} 轮，拒绝 {attempts - accepted} 轮。使用模型 `{models}`。", "",
        "| 数据集 | 验收通过 | 保留版 | 规则数 |", "| --- | ---: | --- | ---: |",
    ]
    for name, task in tasks.items():
        start, end = task["initial"], task["retained"]
        lines.append(f"| [{name}]({name}/report.md) | {task['accepted']} / {len(task['rounds'])} | "
                     f"[{end['version']}]({name}/versions/{end['version']}/lfs.py) | "
                     f"{start['n_lfs']} → {end['n_lfs']} |")
    for agg in AGGREGATORS:
        lines += ["", f"## {agg}", "",
                  "| 数据集与保留版 | 全量 Macro-F1 | 变化（百分点） | 输出覆盖率 | 已覆盖准确率 |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for name, task in tasks.items():
            version = task["retained"]["version"]
            title = f"[{name} · {version}]({name}/versions/{version}/{agg}/metrics.json)"
            lines.append(_comparison(title, task["initial"][agg], task["retained"][agg]))
        lines.append(_comparison("**六任务均值**", **summary["averages"][agg]))
    lines += ["", "## 验收和模型用量", "",
              "Q 在每个真实类别内计算（正确数 − 误标数）/ 样本数，再对类别等权平均。"
              f"六任务共记录 {usage['calls']} 次返回，输入 {usage['input_tokens']:,}、"
              f"输出 {usage['output_tokens']:,}，共 {usage['total_tokens']:,} Token。", "",
              "| 数据集 | 父版 → 候选版 | 验证 ΔQ | 门槛 | 决策 | 调用次数 | 输入 Token | 输出 Token | 合计 |",
              "| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |"]
    for name, task in tasks.items():
        for r in task["rounds"]:
            u, version = r["usage"], r["candidate"]
            link = f"[{r['parent']} → {version}]({name}/versions/{version}/results/decision.json)"
            lines.append(f"| [{name}]({name}/tokens.csv) | {link} | {r['delta_q']:+.6f} | {r['epsilon']:g} | "
                         f"{'接受' if r['accepted'] else '拒绝'} | {u['calls']} | {u['input_tokens']:,} | "
                         f"{u['output_tokens']:,} | {u['total_tokens']:,} |")
    return "\n".join(lines) + "\n"


def generate_report():
    if len(TASKS) != 6:
        raise ValueError("本域报告需要完整的六任务清单")
    tasks = {name: check_task(name) for name in TASKS}
    averages = {agg: {phase: _average(tasks, agg, phase) for phase in ("initial", "retained")}
                for agg in AGGREGATORS}
    summary = dict(tasks=tasks, averages=averages, usage=_sum_usage([t["usage"] for t in tasks.values()]))
    report = _render(summary)
    write_json(ROOT / "summary.json", summary)
    (ROOT / "report.md").write_text(report, encoding="utf-8")
    return summary


if __name__ == "__main__":
    generate_report()
