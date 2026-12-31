"""Draw the two paper panels from grid.csv using numeric vector rectangles and text."""
from pathlib import Path
import csv
import sys
import tempfile
import os

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent

# Do not persist font caches alongside the published figure.
with tempfile.TemporaryDirectory(dir=HERE) as cache:
    os.environ["MPLCONFIGDIR"] = cache
    import matplotlib as mpl
    mpl.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap, Normalize
    from matplotlib.patches import Rectangle
    from matplotlib import font_manager
    import numpy as np


def draw(grid):
    family = "Times New Roman" if any(f.name=="Times New Roman" for f in font_manager.fontManager.ttflist) else "STIXGeneral"
    mpl.rcParams.update({"font.family":family,"mathtext.fontset":"stix",
                         "pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"path",
                         "svg.hashsalt":"ResCoLF_beta_gamma", "axes.unicode_minus":False})
    fig = plt.figure(figsize=(7.06,2.77),facecolor="white")
    text = "#16212E"
    specs = [
        ("source_lr_pct","(a) In-domain Macro-F1 (%)",79.2,["#f2f7fd","#c7dff5","#80b6df","#347eb9","#184d84"]),
        ("transfer_lr_pct","(b) Transfer Macro-F1 (%)",71.0,["#f2faf8","#c5e8e0","#77c7bb","#278f87","#005452"]),
    ]
    for panel,(field,title,lo,colors) in enumerate(specs):
        x = 0.087+0.500*panel
        y,w,h = 0.214,0.327,0.626
        ax = fig.add_axes([x,y,w,h])
        ax.set(xlim=(0,3),ylim=(3,0))
        ax.set_axis_off()
        norm = Normalize(lo,lo+0.8)
        cmap = LinearSegmentedColormap.from_list(field,colors,N=1024)
        for i,g in enumerate((0.025,0.05,0.10)):
            for j,b in enumerate((0.125,0.25,0.50)):
                value=grid[b,g][field]
                assert lo <= value <= lo+0.8
                color=cmap(norm(value))
                ax.add_patch(Rectangle((j,i),1,1,facecolor=color,edgecolor="none"))
                srgb=np.array(color[:3])
                luminance = np.where(srgb<=0.04045,srgb/12.92,((srgb+0.055)/1.055)**2.4) @ [0.2126,0.7152,0.0722]
                ink="white" if luminance<0.179 else "#091721"
                ax.text(j+.5,i+.5,f"{value:.3f}",ha="center",va="center",
                        fontsize=11.25,color=ink)
        for loc in [1,2]:
            ax.axhline(loc,color="white",linewidth=1.20,zorder=2)
            ax.axvline(loc,color="white",linewidth=1.20,zorder=2)
        ax.add_patch(Rectangle((1,1),1,1,fill=False,linewidth=1.85,edgecolor="black",zorder=4))
        ax.text(0.5,1.130,title,ha="center",va="center",fontweight="bold",fontsize=12,
                transform=ax.transAxes,color=text)
        for j,lab in enumerate(("0.125","0.25","0.50")):
            ax.text(j+.5,3.245,lab,ha="center",va="center",fontsize=10.5,color=text)
        for i,lab in enumerate(("0.025","0.05","0.10")):
            ax.text(-0.105,i+.5,lab,ha="right",va="center",fontsize=10.5,color=text)
        ax.text(1.5,3.69,r"$\beta$",ha="center",va="center",fontsize=14,color=text)
        ax.text(-0.645,1.47,r"$\gamma$",ha="center",va="center",fontsize=14,color=text)
        cax=fig.add_axes([x+w+0.016,y,0.011,h])
        # Rectangles rather than a rasterized color bar keep PDF and SVG fully vector.
        bar=fig.colorbar(mpl.cm.ScalarMappable(norm=norm,cmap=cmap),cax=cax,
                         ticks=lo+np.arange(5)*.2,format="%.1f")
        bar.outline.set_visible(False)
        bar.ax.tick_params(length=2.1,pad=2.5,width=.55,labelsize=8.5,color="#394658",labelcolor=text)
        bar.solids.set_rasterized(False)
        bar.solids.set_edgecolor("face")
    for ext in ("pdf","svg","png"):
        fig.savefig(HERE/("beta_gamma."+ext),dpi=600,facecolor="white")
    plt.close(fig)


if __name__=="__main__":
    with (HERE/"grid.csv").open(encoding="utf-8-sig",newline="") as f:
        rows = list(csv.DictReader(f))
    grid={(float(row["beta"]),float(row["gamma"])):{k:float(row[k]) for k in
          ("source_lr_pct","transfer_lr_pct")} for row in rows}
    assert len(grid)==len(rows)==9
    draw(grid)
