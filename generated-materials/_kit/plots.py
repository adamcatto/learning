"""Shared figure style: one look for every booklet, light and dark from one source."""
import os, re, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap
HERE = os.path.dirname(os.path.abspath(__file__))
for f in ("Archivo-Regular.ttf", "Archivo-SemiBold.ttf"): fm.fontManager.addfont(f"{HERE}/fonts/{f}")

INK, MUTE, GRID, PAPER, FILL = "#17181c", "#62656e", "#d9dbe0", "#ffffff", "#eef0f3"
BLUE, RED, TEAL, GOLD, VIOLET = C = ["#2563c9", "#d8343a", "#0a9080", "#c98a00", "#7a4fd0"]
DARK = {INK: "#ececf0", MUTE: "#a0a3ad", GRID: "#34363d", PAPER: "#111214", FILL: "#212329",
        BLUE: "#5b8def", RED: "#ec5f5f", TEAL: "#1fa08c", GOLD: "#c48a1c", VIOLET: "#9a76e6"}
plt.rcParams.update({
    "font.family": ["Archivo", "DejaVu Sans"], "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.labelsize": 9, "axes.edgecolor": MUTE, "axes.linewidth": .7,
    "axes.labelcolor": INK, "text.color": INK, "xtick.color": MUTE, "ytick.color": MUTE,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": False, "grid.color": GRID, "grid.linewidth": .7, "lines.linewidth": 1.8,
    "lines.solid_capstyle": "round", "axes.prop_cycle": plt.cycler(color=C), "legend.frameon": False,
    "legend.fontsize": 8.5, "figure.facecolor": PAPER, "axes.facecolor": PAPER, "savefig.facecolor": PAPER,
    "svg.fonttype": "path", "mathtext.fontset": "custom", "mathtext.rm": "Archivo", "mathtext.it": "Archivo",
    "mathtext.bf": "Archivo:bold", "image.interpolation": "nearest", "image.origin": "lower", "svg.hashsalt": "kit",
})
plate = LinearSegmentedColormap.from_list("plate", ["#ffffff", "#b9c4d6", "#5d6f93", "#1d2440", "#06070d"])  # negative plate
glow = LinearSegmentedColormap.from_list("glow", ["#000000", "#1b1140", "#6a2470", "#c8413f", "#f59a3a", "#fff6d8"])
diverge = LinearSegmentedColormap.from_list("diverge", ["#1d4fa8", "#8fb0e6", "#f1f1f3", "#ee9a97", "#b8222a"])

def fig(w=6.5, h=3.2, **k): return plt.figure(figsize=(w, h), **k)

def bare(ax, title=None):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    if title: ax.set_title(title, fontsize=8.5, fontweight="normal", loc="left", pad=3)
    return ax

def label(ax, x, y, s, **k):
    return ax.text(x, y, s, **{"fontsize": 8.5, "color": INK, **k})

def arrow(ax, a, b, **k):
    ax.annotate("", b, a, arrowprops={"arrowstyle": "-|>", "color": MUTE, "lw": .9, "shrinkA": 0, "shrinkB": 0, "mutation_scale": 8, **k})

def save(f, name, out=None, dpi=200):
    """Write name.svg and name-dark.svg (same drawing, theme colours swapped)."""
    out = out or os.environ["FIGDIR"]; p = f"{out}/{name}"
    f.savefig(p + ".svg", bbox_inches="tight", pad_inches=.04, dpi=dpi, metadata={"Date": None}); plt.close(f)
    s = re.sub(r"<metadata>.*?</metadata>", "", open(p + ".svg").read(), flags=re.S)
    s = re.sub(r' d="[^"]*"', lambda m: re.sub(r"(\d+\.\d{2})\d+", r"\1", m[0]), s)   # shorter paths
    open(p + ".svg", "w").write(s)
    parts = re.split(r'(href="data:[^"]*")', s)
    for i in range(0, len(parts), 2): parts[i] = re.sub("|".join(DARK), lambda m: DARK[m[0]], parts[i])
    open(p + "-dark.svg", "w").write("".join(parts))
