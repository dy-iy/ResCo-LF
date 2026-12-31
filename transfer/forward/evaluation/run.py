"""复现早期多数票、固定 C=1 的对照结果，主实验见 ../run_transfer.py。"""

from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(1, str(Path(__file__).resolve().parents[1]))

from downstream import fit_and_score
from evaluate import OUT, ROOT, evaluate, load_target, metrics, read_json, source_rules, write_json
from report import write_reports


def run():
    manifest = read_json(ROOT / "manifest.json")
    rules = {key: source_rules(spec) for key, spec in manifest.items()}
    direct, downstream = {}, {}
    for key, spec in manifest.items():
        print(f"{key} {spec['source_version']} ({spec['n_lfs']} LF)", flush=True)
        rows, gold = load_target(spec)
        result, weak, labels = evaluate(key, spec, *rules[key], rows, gold)
        direct[key] = {"original": result}
        test = result["test"]
        print(f"  simple_vote F1={test['f1']:.2%}, Q={test['q']:.4f}, coverage={test['coverage']:.2%}",
              flush=True)
        lr = fit_and_score(rows["train"], weak, rows["test"], gold["test"], labels, metrics)
        downstream[key] = {"original": {
            "source_version": spec["source_version"], "lf_sha256": spec["sha256"],
            "weak_labels_sha256": result["weak_labels_sha256"],
            "target_split_sha256": spec["target_split_sha256"], **lr,
        }}
        score = f"F1={lr['test']['f1']:.2%}" if lr["test"] else lr["status"]
        print(f"  TF-IDF + LR n={lr['train']['used']}, {score}", flush=True)

    mean = {field: sum(d["original"]["test"][field] for d in direct.values()) / len(direct)
            for field in ("f1", "q", "coverage")}
    write_json(OUT / "summary.json", {"directions": direct, "averages": {"transfer": {"original": mean}}})
    (OUT / "downstream").mkdir(exist_ok=True)
    write_json(OUT / "downstream/summary.json", {"directions": downstream})
    write_reports()
    print(f"simple_vote mean F1={mean['f1']:.2%}, Q={mean['q']:.4f}, coverage={mean['coverage']:.2%}")


if __name__ == "__main__":
    run()
