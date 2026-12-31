"""Run this dataset with its parent ablation's settings."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from run import run_cli
    run_cli(Path(__file__).resolve().parent.name)
