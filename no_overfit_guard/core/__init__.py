"""从 benchmark 复用编译器、反馈、专家和任务工具依赖。"""

from pathlib import Path

__path__.append(str(Path(__file__).resolve().parents[2] / "benchmark" / "core"))
