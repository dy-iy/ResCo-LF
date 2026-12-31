"""Plot the measured B sweep after all five budgets and their scores pass audit."""
import csv
import json
import os
from math import ceil, floor
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BUDGETS = [1, 3, 5, 7, 9]


def draw(rows, audit):
    import matplotlib as mpl
    from matplotlib.figure import Figure

    if [int(r["B"]) for r in rows] != BUDGETS or audit["scores"]["completed"] != 85:
        raise ValueError("A full 7+10 comparison requires 85 scores. See summary.csv for common cases.")
    source, transfer = [[float(r[k + "_lr_pct"]) for r in rows] for k in ("source", "transfer")]
    for r in rows:
        if int(r["source_n"]) != 7 or int(r["transfer_n"]) != 10:
            raise ValueError("Incomplete evaluation panel")
    mpl.rcParams.update({"font.family": ["Times New Roman", "STIXGeneral"],
                         "mathtext.fontset": "stix", "pdf.fonttype": 42,
                         "svg.fonttype": "path", "svg.hashsalt": "rescolf_b"})
    ink, blue, teal = "#152638", "#18578e", "#006b61"
    fig = Figure(figsize=(4.3, 2.8), facecolor="white")
    ax = fig.add_axes([.144, .201, .827, .663])
    ax.spines[["top", "right"]].set_visible(False)
    for edge in ("left", "bottom"):
        ax.spines[edge].set(color="#93a2b1", linewidth=.65)
    low, high = 5 * floor(min(transfer + source) / 5), 5 * ceil(max(transfer + source) / 5)
    margin = max(3, (high-low) / 6)
    ax.tick_params(colors=ink, length=2.5, width=.65, labelsize=9, pad=4)
    ax.set(xlim=(.30, 9.70), ylim=(low-margin, high+margin),
           xticks=BUDGETS, yticks=range(low, high+1, 5))
    ax.set_xlabel(r"Edit budget per iteration $B$", color=ink, fontsize=11, labelpad=4)
    ax.set_ylabel("Mean Macro-F1 (%)", color=ink, fontsize=11, labelpad=5)
    ax.grid(axis="y", color="#dce3ea", linewidth=.55)
    ax.set_axisbelow(True)
    for values, label, color, style, marker, dy in (
        (source, "In-domain", blue, "-", "o", 5),
        (transfer, "Transfer", teal, (0, (3.7, 2)), "s", -7),
    ):
        ax.plot(BUDGETS, values, label=label, color=color, linestyle=style, lw=1.6,
                marker=marker, markersize=5, markeredgecolor="white", markeredgewidth=.7)
        for b, v in zip(BUDGETS, values):
            ax.annotate(f"{v:.2f}", (b, v), xytext=(0, dy), textcoords="offset points",
                        ha="center", va="bottom" if dy > 0 else "top", color=color,
                        fontsize=10, weight="bold", bbox=dict(fc="white", ec="none", pad=.6))
    ax.legend(frameon=False, loc="center", bbox_to_anchor=(.5, 1.10), ncol=2,
              fontsize=10.5, handlelength=2.3, columnspacing=1.9, handletextpad=.6, labelcolor=ink)
    for ext in ("pdf", "svg", "png"):
        fig.savefig(HERE / f"edit_budget.{ext}", dpi=400, facecolor="white")


if __name__ == "__main__":
    with (HERE / "summary.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    audit = json.loads((HERE / "audit.json").read_text(encoding="utf-8"))
    with TemporaryDirectory(dir=HERE) as cache:
        os.environ["MPLCONFIGDIR"] = cache
        draw(rows, audit)
