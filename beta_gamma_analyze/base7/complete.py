"""Audit SMS/YCS runs and fit any missing in-domain LR models. No API calls."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import sys

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parent))
from run import PAIRS, REPO, ROOT, SUPPLEMENT, archive, read, write
from audit import require, verify_branch, verify_control
from live_lr import DEFAULT, retained, source_lr


def complete(only_check=False):
    records, controls, stages = [], {}, Counter()
    for dataset in SUPPLEMENT:
        traces = read(REPO / "beta_gamma_heatmap" / "traces" / f"{dataset}.json")
        controls[dataset] = verify_control(dataset, traces)
        control, _ = retained(DEFAULT, archive(dataset))
        require(control.name == controls[dataset], control)
        source_lr(control, train=False)
        for group, cell in PAIRS.items():
            folder = ROOT / group / dataset
            version, accepted = retained(cell, folder)
            rounds = verify_branch(group, dataset, traces)
            records.extend(rounds)
            with (folder / "tokens.csv").open(encoding="utf-8-sig", newline="") as stream:
                usage = list(csv.DictReader(stream))
            require(sum(r["live_calls"] for r in rounds) == len(usage), folder / "tokens.csv")
            stages.update(r["阶段"] for r in usage)
            lr = source_lr(version, train=not only_check)
            require(lr.get("status", "completed") == "completed", version)
            print(group, dataset, version.name, accepted, f"{100*lr['test']['macro_f1']:.4f}", flush=True)
    summary = dict(control=controls, completed=len(records)//4, rounds=len(records),
                   shared=sum(r["origin"] == "shared" for r in records),
                   live=sum(r["origin"] == "live" for r in records),
                   accepted=sum(r["accepted"] for r in records),
                   calls=sum(r["live_calls"] for r in records),
                   tokens=sum(r["tokens"] for r in records), stages=dict(stages),
                   expert_errors=sum(r["agent_errors"] for r in records))
    require(summary["shared"] == 16 and summary["live"] == 48, summary)
    if not only_check:
        with (OUT / "rounds.csv").open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=records[0])
            writer.writeheader()
            writer.writerows(records)
        write(OUT / "audit.json", summary)
    print(summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only-check", action="store_true", help="Read existing files without fitting or writing")
    complete(parser.parse_args().only_check)
