"""从本任务的冻结规则开始迭代。"""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from run import main
    main(Path(__file__).resolve().parent.name)
