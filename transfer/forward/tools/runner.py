"""冻结源 LF，在目标训练投票上拟合 Snorkel，并以同一批投票做简单多数票。"""

from importlib.metadata import version
from os.path import relpath
from pathlib import Path
import re
import shutil

import numpy as np

from evaluate import FILES, digest, source_path, source_rules, write_csv, write_json


AGGREGATORS = ("simple_vote", "Snorkel")


def freeze(folder, spec, sync=False):
    src = source_path(spec)
    dest = folder / "versions/v1/lfs.py"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if sync or not dest.exists():
        shutil.copyfile(src, dest)
    runner, lfs = source_rules(spec, dest)
    source_dir = Path(relpath(src.parent, folder))
    direction = (folder.name.replace("_to_", " → ").replace("EDOS ", "EDOS A ")
                 .replace("RottenTomatoes", "Rotten Tomatoes").replace("JobScams", "Job Scams"))
    config = {
        "experiment": folder.name, "direction": direction,
        "source_dataset": spec["source"], "source_version": spec["source_version"],
        "target_dataset": spec["target"], "target_reference_version": None,
        "target_reference_dir": None, "transfer_version": "v1",
        "source_lfs": (source_dir / src.name).as_posix(),
        "source_lf_quality": (source_dir / "results/lf_quality.csv").as_posix(),
        "aggregators": list(AGGREGATORS), "labels": spec["labels"],
    }
    write_json(folder / "config.json", config)
    meta = {**config, "source_path": config["source_lfs"], "source_exists": True,
            "source_sha256": spec["sha256"], "target_lfs_path": "versions/v1/lfs.py",
            "target_lfs_sha256": digest(dest), "matches_source": True}
    return runner, lfs, meta


def classification_metrics(gold, pred, labels):
    """全量分数只平均任务类别，弃权计入对应真实类的漏报。"""
    result = {"n_samples": len(gold), "accuracy": float((pred == gold).mean()) if len(gold) else None}
    for i, label in enumerate(labels):
        actual, predicted = gold == i, pred == i
        tp = int((actual & predicted).sum())
        n, m = int(actual.sum()), int(predicted.sum())
        result[label] = dict(support=n, precision=tp / m if m else 0.,
                             recall=tp / n if n else 0., f1=2 * tp / (n + m) if n + m else 0.)
    result["macro_f1"] = sum(result[name]["f1"] for name in labels) / len(labels)
    return result


def evaluate_predictions(gold, pred, labels):
    used = pred != -1
    correct = int((pred == gold).sum())
    return {
        "correct": correct, "incorrect_labeled": int(used.sum()) - correct,
        "all_samples": classification_metrics(gold, pred, labels),
        "covered_only": classification_metrics(gold[used], pred[used], labels),
        "confusion": {
            label: {name: int(((gold == i) & (pred == j)).sum())
                    for j, name in [*enumerate(labels), (-1, "abstain")]}
            for i, label in enumerate(labels)
        },
    }


def transfer_quality(runner, names, gold, matrices, labels, source):
    # benchmark 的逐 LF 冲突率适用于任意类别数，分母为所有训练样本。
    quality = runner.lf_quality(names, gold["valid"], matrices["valid"], matrices["train"])
    for j, record in enumerate(quality):
        train, test = matrices["train"][:, j], matrices["test"][:, j]
        active = test != -1
        acc = float((test[active] == gold["test"][active]).mean()) if active.any() else None
        classes = np.unique(train[train != -1])
        if not len(classes) and not active.any():
            status = "休眠未触发"
        elif acc is not None and acc >= 0.8:
            status = "有效迁移"
        elif acc is not None and acc < 0.6:
            status = "域偏移失配"
        else:
            status = "低频或中等迁移"
        src = source[record["lf_name"]]
        record.update(
            polarity=labels[classes[0]] if len(classes) == 1 else "mixed" if len(classes) else "none",
            source_valid_accuracy=src["验证集投票准确率"], source_train_coverage=src["训练覆盖率"],
            test_votes=int(active.sum()), test_coverage=float(active.mean()), test_accuracy=acc,
            transfer_status=status,
        )
    return quality


def aggregate(runner, agg, matrices, valid_gold):
    pred, probs = {}, {}
    model = None
    if agg == "Snorkel":
        prior = runner.estimate_class_balance(valid_gold)
        model, pred["train"], probs["train"] = runner.snorkel_aggregate(matrices["train"], prior)
        for s in ("valid", "test"):
            pred[s], probs[s] = runner.predict_labels(model, matrices[s])
        info = dict(library="snorkel", version=version("snorkel"), device="cpu", n_epochs=500,
                    seed=42, fit_split="train", class_balance=prior, class_balance_source="valid",
                    class_balance_sample_count=len(valid_gold), validation_gold_usage="class_balance_only")
    else:
        for s, matrix in matrices.items():
            pred[s], probs[s] = runner.simple_vote(matrix)
        info = dict(library="simple_vote", fit_split=None, class_balance_source="not_used",
                    validation_gold_usage="evaluation_only")
    info.update(tie_break_policy="abstain", all_abstain_policy="abstain",
                train_gold_used_for_fit=False, test_gold_used_for_fit=False)
    return pred, probs, info, model


def render_report(metrics, labels):
    from YouTube_to_SMS.tools.runner import percent

    lines = [
        f"# {metrics['transfer']['direction']} · v1 · {metrics['aggregator']} · {metrics['n_lfs']} LF",
        "", "| 指标 | 训练集 | 验证集 | 测试集 |", "| --- | ---: | ---: | ---: |",
    ]
    for key, title in (("n_samples", "样本数"), ("n_labeled", "输出数"), ("n_abstained", "弃权数"),
                       ("lf_coverage", "LF 覆盖率"), ("coverage", "输出覆盖率"), ("conflict_rate", "冲突率")):
        fmt = str if key.startswith("n_") else percent
        lines.append(f"| {title} | " + " | ".join(fmt(metrics[s][key]) for s in FILES) + " |")
    for group, scope in (("all_samples", "全量"), ("covered_only", "已覆盖")):
        for key, name in (("accuracy", "准确率"), ("macro_f1", "Macro-F1")):
            values = [percent(metrics[s][group][key]) for s in ("valid", "test")]
            lines.append(f"| {scope}{name} | — | {values[0]} | {values[1]} |")
    lines += ["", "| 类别与指标 | 验证全量 | 验证已覆盖 | 测试全量 | 测试已覆盖 |",
              "| --- | ---: | ---: | ---: | ---: |"]
    for label in labels:
        for key in ("precision", "recall", "f1"):
            values = [percent(metrics[s][group][label][key]) for s in ("valid", "test")
                      for group in ("all_samples", "covered_only")]
            lines.append(f"| {label} {key} | " + " | ".join(values) + " |")
    lines += ["", "[LF 投票](../results/lf_votes.csv) · [LF 迁移质量](../results/lf_quality.csv) · "
              "[弱标签](weak_labels.csv)", ""]
    return "\n".join(lines)


def run_transfer_weak_labels(folder, spec, rows, gold, labels, sync=False):
    from YouTube_to_SMS.tools.runner import load_source_lf_quality, save_shared_results

    runner, lfs, meta = freeze(folder, spec, sync)
    version_dir = folder / "versions/v1"
    names = [lf.__name__ for lf in lfs]
    matrices = {s: runner.apply_lfs(items, lfs) for s, items in rows.items()}
    source = load_source_lf_quality(folder, meta)
    quality = transfer_quality(runner, names, gold, matrices, labels, source)
    save_shared_results(version_dir / "results", names, rows, matrices, quality, meta)

    columns = ["p_" + re.sub(r"[^a-z0-9]+", "_", name.lower()) for name in labels]
    for agg in AGGREGATORS:
        pred, probs, info, model = aggregate(runner, agg, matrices, gold["valid"])
        out = version_dir / agg
        out.mkdir(exist_ok=True)
        if model is not None:
            model.save(str(out / "snorkel_model.pkl"))
        weak = out / "weak_labels.csv"
        write_csv(weak, ["split", "id", "text", "weak_label", *columns],
                  ([s, row["id"], row["text"], labels[p] if p != -1 else "abstain",
                    *(f"{v:.6f}" for v in pr)]
                   for s in FILES for row, p, pr in zip(rows[s], pred[s], probs[s], strict=True)))
        metrics = {
            "schema_version": 2, "lf_version": "v1", "aggregator": agg, "n_lfs": len(names),
            "transfer": meta, "weak_labels_sha256": digest(weak),
            "data_split": {"dataset": spec["target"], "counts": spec["counts"], "files": FILES,
                           "csv_sha256": spec["target_split_sha256"]},
            "label_model": {**info, "probability_class_order": labels},
            **{s: runner.vote_stats(matrices[s], pred[s]) for s in FILES},
        }
        for s in gold:
            metrics[s].update(evaluate_predictions(gold[s], pred[s], labels))
        write_json(out / "metrics.json", metrics)
        (out / "report.md").write_text(render_report(metrics, labels), encoding="utf-8")
        t = metrics["test"]
        print(f"  {agg} coverage={t['coverage']:.2%} F1={t['all_samples']['macro_f1']:.2%}", flush=True)
