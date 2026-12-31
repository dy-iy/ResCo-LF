"""复用 benchmark 的工作流，仅更改抗过拟合开关的默认值。"""

from dataclasses import dataclass
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmark.core import workflow as _base

load_dataset_tools = _base.load_dataset_tools
build_workflow = _base.build_workflow


@dataclass(frozen=True)
class ResCoConfig(_base.ResCoConfig):
    enable_overfit_guard: bool = False


def run_iterations(folder, current_version, rounds, *, config=None):
    cfg = config if config is not None else ResCoConfig()
    if cfg.enable_overfit_guard:
        raise ValueError("no_overfit_guard 目录仅用于关闭抗过拟合机制的实验")
    return _base.run_iterations(folder, current_version, rounds, config=cfg)
