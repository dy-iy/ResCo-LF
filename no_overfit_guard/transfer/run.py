"""运行本实验四轮保留版的双向迁移。"""

from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ablations.transfer import main


if __name__ == "__main__":
    main(default_arm=Path(__file__).resolve().parents[1].name)
