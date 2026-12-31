"""Plot the first four attempts on seven base tasks and ten transfer directions."""
import csv
import os
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent
ROUNDS = ("T_1", "T_2", "T_3", "default")


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_scores():
    cases = [r for r in read(DATA.parent / "beta_gamma_analyze" / "base7" / "by_case.csv")
             if (float(r["beta"]), float(r["gamma"])) == (0.25, 0.05)]
    details = {(r["domain"], r["case"], r["setting"]): r
               for r in read(DATA / "details.csv")}
    scores = {"source": [], "transfer": []}
    for case in cases:
        domain, name = case["domain"], case["case"]
        rows = [details[domain, name, key] for key in ROUNDS]
        for t, row in enumerate(rows, 1):
            assert row["status"] == "completed" and int(row["T"]) == t
            assert tuple(float(row[k]) for k in ("B", "beta", "gamma", "epsilon")) == (5, .25, .05, .01)
        values = [float(r["lr_test_f1_pct"]) for r in rows]
        assert abs(values[-1] - float(case["lr_f1_pct"])) < 1e-8
        scores[domain].append(values)
    for domain, count in (("source", 7), ("transfer", 10)):
        assert len({r["case"] for r in cases if r["domain"] == domain}) == len(scores[domain]) == count
    assert {c["case"] for c in cases if c["domain"] == "source"} == {
        "SMS", "YouTube", "IMDb", "Yelp", "AGnews", "EDOS", "Youtube_Collusion_Scam"}
    return np.array(scores["source"]), np.array(scores["transfer"])


def draw(source, transfer):
    import matplotlib as mpl
    from matplotlib.figure import Figure

    mpl.rcParams.update({"font.family": ["Times New Roman", "STIXGeneral"],
                         "mathtext.fontset": "stix", "pdf.fonttype": 42,
                         "svg.fonttype": "path", "svg.hashsalt": "rescolf_t"})
    ink, blue, teal = "#152638", "#18578e", "#006b61"
    fig = Figure(figsize=(4.3, 2.8), facecolor="white")
    ax = fig.add_axes([.144, .201, .827, .663])
    ax.spines[["top", "right"]].set_visible(False)
    for edge in ("left", "bottom"):
        ax.spines[edge].set(color="#93a2b1", linewidth=.65)
    ax.tick_params(colors=ink, length=2.5, width=.65, labelsize=9, pad=4)
    ax.set(xlim=(.72, 4.28), ylim=(57, 92), xticks=[1, 2, 3, 4], yticks=range(60, 91, 5))
    ax.set_xlabel(r"Iteration budget $T$", color=ink, fontsize=11, labelpad=4)
    ax.set_ylabel("Mean Macro-F1 (%)", color=ink, fontsize=11, labelpad=5)
    ax.grid(axis="y", color="#dce3ea", linewidth=.55)
    ax.set_axisbelow(True)
    for data, label, color, style, marker, dy in (
        (source, "In-domain", blue, "-", "o", 5),
        (transfer, "Transfer", teal, (0, (3.7, 2)), "s", -7),
    ):
        values = data.mean(axis=0)
        ax.plot(range(1, 5), values, label=label, color=color, linestyle=style, lw=1.6,
                marker=marker, markersize=5, markeredgecolor="white", markeredgewidth=.7)
        for t, v in enumerate(values, 1):
            ax.annotate(f"{v:.2f}", (t, v), xytext=(0, dy), textcoords="offset points",
                        ha="center", va="bottom" if dy > 0 else "top", color=color,
                        fontsize=10, weight="bold", bbox=dict(fc="white", ec="none", pad=.6))
    ax.legend(frameon=False, loc="center", bbox_to_anchor=(.5, 1.10), ncol=2,
              fontsize=10.5, handlelength=2.3, columnspacing=1.9, handletextpad=.6, labelcolor=ink)
    for ext in ("pdf", "svg", "png"):
        fig.savefig(HERE / f"iteration_budget.{ext}", dpi=400, facecolor="white")


if __name__ == "__main__":
    source, transfer = load_scores()
    for name, data in (("In-domain", source), ("Transfer", transfer)):
        print(name, data.mean(axis=0), "gains", np.diff(data.mean(axis=0)))
    with TemporaryDirectory(dir=HERE) as cache:
        os.environ["MPLCONFIGDIR"] = cache
        draw(source, transfer)
