"""运行指定方向或全部六组迁移，保存冻结规则、弱标签、下游结果和报告。"""

import argparse
import sys

sys.dont_write_bytecode = True

from evaluate import ROOT, load_target, read_json
from tools.report import generate_report
from tools.runner import AGGREGATORS, run_transfer_weak_labels


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    manifest = read_json(ROOT / "manifest.json")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--direction", nargs="+", choices=manifest, help="默认运行清单全部方向")
    parser.add_argument("--sync-source", action="store_true", help="从已验收的源脚本重新同步冻结副本")
    parser.add_argument("--aggregators", nargs="+", choices=AGGREGATORS, default=AGGREGATORS,
                        help="下游聚合器，弱标签阶段始终对同一组投票做两种聚合")
    stage = parser.add_mutually_exclusive_group()
    stage.add_argument("--only-weak", action="store_true")
    stage.add_argument("--only-lr", action="store_true")
    stage.add_argument("--only-report", action="store_true")
    stage.add_argument("--only-bert", action="store_true")
    parser.add_argument("--with-bert", action="store_true", help="追加 bert-base-cased 微调")
    parser.add_argument("--bert-args", nargs=argparse.REMAINDER, default=[])
    args = parser.parse_args()
    if args.with_bert and (args.only_weak or args.only_report or args.only_lr):
        parser.error("--with-bert 与 --only-weak、--only-report、--only-lr 不能同时使用")
    if args.bert_args and not (args.only_bert or args.with_bert):
        parser.error("--bert-args 需要 --with-bert 或 --only-bert")
    if not args.only_report:
        for key in dict.fromkeys(args.direction or manifest):
            spec = manifest[key]
            folder = ROOT / key
            labels = tuple(spec["labels"][str(i)] for i in range(len(spec["labels"])))
            print(f"\n{key} {spec['source_version']} ({spec['n_lfs']} LF)", flush=True)
            rows, gold = load_target(spec)
            if not args.only_lr and not args.only_bert:
                run_transfer_weak_labels(folder, spec, rows, gold, labels, args.sync_source)
            if not args.only_weak and not args.only_bert:
                from tools.train_logistic import train_logistic_for_aggregator
                for agg in args.aggregators:
                    lr = train_logistic_for_aggregator(folder / "versions/v1", agg, rows, gold, labels, spec)
                    result = f"F1={lr['test']['macro_f1']:.2%}" if "test" in lr else lr["reason"]
                    print(f"  {agg} LR n={lr['train']['used']} {result}", flush=True)
            if args.with_bert or args.only_bert:
                from tools.train_bert import run_bert
                run_bert(folder, spec, rows, gold, labels, args.aggregators, args.bert_args)

    if args.only_bert and ("--plan" in args.bert_args or "--check-data" in args.bert_args):
        return
    # 单独重跑一组时，汇总表保留其余已完成方向。
    completed = {k: spec for k, spec in manifest.items()
                 if all((ROOT / k / "versions/v1" / agg / "metrics.json").is_file() for agg in AGGREGATORS)}
    if not completed:
        parser.error("尚无完整弱标签结果，请先运行弱标签阶段")
    report, _ = generate_report(ROOT, completed)
    print(f"\n{len(completed)} 个方向的汇总已保存到 {report}", flush=True)


if __name__ == "__main__":
    main()
