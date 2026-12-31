"""ResCo-LF 移除抗过拟合机制消融实验。"""

import argparse
from pathlib import Path
import shutil
import sys

sys.dont_write_bytecode = True

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from core.workflow import ResCoConfig, run_iterations


DATASETS = (
    "AGnews",
    "EDOS",
    "IMDb",
    "SMS",
    "Yelp",
    "YouTube",
    "Youtube_Collusion_Scam",
    "sentube_en",
    "rotten_tomatoes",
    "tripadvisor",
    "huffpost_4",
    "cmsb_en",
    "job_scams",
)


def build_parser(default_dataset=None):
    parser = argparse.ArgumentParser(
        description="ResCo-LF 消融实验，关闭新增 LF 训练集命中门控、五折波动惩罚与未标注集投票冲突惩罚"
    )
    if default_dataset is None:
        parser.add_argument(
            "--dataset",
            required=True,
            choices=DATASETS,
            help="目标数据集名称",
        )
    parser.add_argument("--version", default="v1", help="起始版本（默认 v1）")
    parser.add_argument("--iterations", type=int, default=4, help="追加迭代轮数（0 表示仅评估当前版本，默认 4）")
    parser.add_argument("--max-lf-changes", type=int, default=5, help="每轮最终保留的最大 LF 改动预算 B（默认 5）")
    parser.add_argument("--acceptance-epsilon", type=float, default=0.01, help="外层验收最小 ΔQ 门槛（默认 0.01）")
    parser.add_argument("--rejection-patience", type=int, default=3, help="连续拒绝提前停止轮数（默认 3）")
    parser.add_argument("--seed", type=int, default=42, help="固定随机种子（默认 42）")
    # 消融开关
    parser.add_argument("--no-distiller", action="store_true", help="消融：关闭残差聚类蒸馏与跨集统计信号卡")
    parser.add_argument("--no-specialists", action="store_true", help="消融：关闭异质双专家分治，退化为单联合 Agent")
    parser.add_argument("--no-compiler", action="store_true", help="消融：关闭贪心子模组合编译，整包直接提交")
    parser.add_argument("--no-overfit-guard", action="store_true", help="兼容开关，默认已关闭抗过拟合机制")
    parser.add_argument("--no-multi-paradigm", action="store_true", help="消融：关闭多范式合成引导，退回单点正则")
    parser.add_argument("--no-micro-repair", action="store_true", help="消融：关闭高潜力微伤单函数微修")
    parser.add_argument("--sequential", action="store_true", help="禁用双专家并发调用，改为串行执行")
    parser.add_argument(
        "--sync-v1-from",
        choices=("benchmark", "more_data_benchmark"),
        default=None,
        help="可选：运行前从对应基线同步冻结起点 v1/lfs.py（仅当 versions/v2 不存在时允许）",
    )
    return parser


def run_cli(default_dataset=None, argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    parser = build_parser(default_dataset=default_dataset)
    args = parser.parse_args(argv)
    dataset = default_dataset or args.dataset
    folder = ROOT_DIR / dataset

    if args.sync_v1_from is not None:
        if (folder / "versions" / "v2").exists():
            raise RuntimeError(f"{dataset} 已存在 v2 及后续版本，为保护实验历史拒绝覆盖 v1/lfs.py。")
        src = ROOT_DIR.parent / args.sync_v1_from / dataset / "versions" / "v1" / "lfs.py"
        if not src.is_file():
            raise FileNotFoundError(f"未找到起点文件：{src}")
        dst = folder / "versions" / "v1" / "lfs.py"
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        print(f"已从 {args.sync_v1_from}/{dataset} 同步起点 v1/lfs.py。", flush=True)

    config = ResCoConfig(
        max_lf_changes=args.max_lf_changes,
        feedback_seed=args.seed,
        acceptance_epsilon=args.acceptance_epsilon,
        rejection_patience=args.rejection_patience,
        enable_distiller=not args.no_distiller,
        enable_specialists=not args.no_specialists,
        enable_compiler=not args.no_compiler,
        enable_overfit_guard=False,
        enable_multi_paradigm=not args.no_multi_paradigm,
        enable_micro_repair=not args.no_micro_repair,
        parallel_specialists=not args.sequential,
    )
    sys.path.insert(0, str(ROOT_DIR.parent))
    from ablations.iterate import run_with_data
    run_with_data(folder, args.version, args.iterations, config, run_iterations)


if __name__ == "__main__":
    try:
        run_cli()
    except (EOFError, KeyboardInterrupt):
        print("\n已停止。", file=sys.stderr)
        raise SystemExit(1)
    except Exception as error:
        print(f"\n停止：{error}", file=sys.stderr)
        raise SystemExit(1)
