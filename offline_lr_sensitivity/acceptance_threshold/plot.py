"""Plot decision stability and the companion downstream scores, using numeric epsilon."""
import csv
import os
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
INK, BLUE, TEAL = "#152638", "#18578e", "#006b61"


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def draw(rows, bounds, scores=False):
    import matplotlib as mpl
    from matplotlib.figure import Figure

    mpl.rcParams.update({"font.family": ["Times New Roman", "STIXGeneral"],
                         "mathtext.fontset": "stix", "pdf.fonttype": 42,
                         "svg.fonttype": "path", "svg.hashsalt": "rescolf_eps"})
    x = [float(r["epsilon"]) for r in rows]
    if x != [0, .005, .01, .02, .05] or any((r["attempts"], r["tasks"]) != ("48", "12") for r in rows):
        raise ValueError("Incomplete threshold grid")
    fig = Figure(figsize=(6.25, 3.05), facecolor="white")
    ax = fig.add_axes([.113, .19, .865, .665])
    ax.spines[["top", "right"]].set_visible(False)
    for edge in ("left", "bottom"):
        ax.spines[edge].set(color="#93a2b1", linewidth=.65)
    ax.tick_params(colors=INK, length=2.5, width=.65, labelsize=9, pad=4)
    ax.set_xticks(x, [f"{e:g}" for e in x])
    ax.set_xlim(-.0032, .0532)
    ax.set_xlabel(r"Acceptance threshold $\epsilon$", color=INK, fontsize=11, labelpad=4)
    ax.grid(axis="y", color="#dce3ea", linewidth=.55)
    ax.set_axisbelow(True)

    if scores:
        if any((r["source_n"], r["transfer_n"]) != ("7", "10") for r in rows):
            raise ValueError("Incomplete downstream panel")
        ax.set(ylim=(61, 94), yticks=range(65, 91, 5))
        ax.set_ylabel("Mean Macro-F1 (%)", color=INK, fontsize=11, labelpad=5)
        series = (("source_lr_pct", "In-domain"), ("transfer_lr_pct", "Transfer"))
        stem = "epsilon_scores"
    else:
        ax.set(ylim=(0, 114), yticks=range(0, 101, 20))
        ax.set_ylabel("Rate (%)", color=INK, fontsize=11, labelpad=5)
        series = (("acceptance_pct", "Acceptance rate"), ("path_agreement_pct", "Path agreement"))
        stem = "epsilon"
        ax.axvspan(float(bounds["lower_decimal"]), float(bounds["upper_decimal"]),
                   color="#dce7f2", linewidth=0, zorder=0, label="Stable interval")
    for i, (field, name) in enumerate(series):
        values = [float(r[field]) for r in rows]
        color = (BLUE, TEAL)[i]
        ax.plot(x, values, label=name, color=color, linestyle=("-", (0, (3.7, 2)))[i], lw=1.6,
                marker=("o", "s")[i], markersize=5, markeredgecolor="white", markeredgewidth=.7)
        for e, value, row in zip(x, values, rows):
            if scores:
                label, up = f"{value:.2f}", i == 0
            else:
                label = f"{row['accepted']}/48" if not i else f"{row['unchanged_tasks']}/12"
                up = (i == 0) != (e == .01)
            ax.annotate(label, (e, value), xytext=(0, 5 if up else -6),
                        textcoords="offset points", ha="center", va="bottom" if up else "top",
                        color=color, fontsize=9.6, weight="bold",
                        bbox=dict(fc="white", ec="none", pad=.5))
    handles, labels = ax.get_legend_handles_labels()
    ids = [0, 1] if scores else [1, 2, 0]
    ax.legend([handles[i] for i in ids], [labels[i] for i in ids],
              frameon=False, loc="center", bbox_to_anchor=(.5, 1.112), ncol=len(ids),
              fontsize=10, handlelength=2.1, columnspacing=1.6, handletextpad=.5, labelcolor=INK)
    for ext in ("pdf", "svg", "png"):
        fig.savefig(HERE / f"{stem}.{ext}", dpi=400, facecolor="white")


if __name__ == "__main__":
    with TemporaryDirectory(dir=HERE) as cache:
        os.environ["MPLCONFIGDIR"] = cache
        bounds = read("stability.csv")[0]
        draw(read("mechanism.csv"), bounds)
        rows = read("summary.csv") if (HERE / "summary.csv").exists() else []
        if len(rows) == 5:
            draw(rows, bounds, scores=True)
