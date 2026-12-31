"""在独立任务包中使用 benchmark 的通用 2/4 分类工具。"""
from importlib import import_module
from pathlib import Path

__path__.append(str(Path(__file__).resolve().parents[3] / "benchmark/AGnews/tools"))
# workflow 按模块名查找工具。这里先解析本任务的 task，再加载共用实现。
for name in ("task", "decision", "runner"):
    import_module("." + name, __name__)
