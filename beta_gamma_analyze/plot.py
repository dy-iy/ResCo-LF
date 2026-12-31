"""Render the paper figure with the existing A_blue layout and seven source tasks."""
import csv
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
if __package__:
    from .heatmap_styles import draw as styles
else:
    from heatmap_styles import draw as styles


def draw(grid):
    if set(grid) != {(b, g) for b in styles.B for g in styles.G}:
        raise ValueError("Expected the complete beta/gamma grid")
    scales = ((84, 85, 86, 87, 88), styles.SCALES[1])
    values = {}
    for i, gamma in enumerate(styles.G):
        for j, beta in enumerate(styles.B):
            row = grid[beta, gamma]
            if (int(row["source_n"]), int(row["transfer_n"])) != (7, 10):
                raise ValueError("Expected seven source datasets and ten transfer directions")
            source = float(row["source_lr_pct"])
            transfer = float(row["transfer_lr_pct"])
            if not scales[0][0] <= source <= scales[0][-1]:
                raise ValueError("Source score outside the color scale")
            if abs(transfer - styles.DATASET[1, i, j]) > 1e-9:
                raise ValueError("Unexpected change to transfer scores")
            values[0, i, j] = source
            values[1, i, j] = transfer

    # Keep the original gallery and its 10-task scale independent of the paper.
    original = styles.SCALES, styles.DATASET
    try:
        styles.SCALES, styles.DATASET = scales, values
        pdf = styles.single(next(s for s in styles.STYLES if s[0] == "A_blue"))
    finally:
        styles.SCALES, styles.DATASET = original
    path = HERE / "beta_gamma_live.pdf"
    path.write_bytes(pdf)
    styles.render(path, path.with_suffix(""), 600)
    subprocess.run(["pdftocairo", "-svg", str(path), str(path.with_suffix(".svg"))], check=True)


if __name__ == "__main__":
    with (HERE / "base7/grid.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 9:
        raise ValueError("Expected nine grid entries")
    draw({(float(r["beta"]), float(r["gamma"])): r for r in rows})
