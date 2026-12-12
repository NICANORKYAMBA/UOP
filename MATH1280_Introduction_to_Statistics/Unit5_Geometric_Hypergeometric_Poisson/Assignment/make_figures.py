"""Charts for the MATH 1280 Unit 5 assignment: geometric G(0.7) and hypergeometric H(5, 15, 4)."""
from math import comb
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Serif"
OUT = Path(__file__).parent / "figures"

def bars(xs, ps, hi, xlabel, note, name, ymax):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    colors = ["#2f6db0" if k == hi else "#b9c7d8" for k in xs]
    ax.bar(xs, ps, color=colors, edgecolor="black", linewidth=0.6)
    for k, v in zip(xs, ps):
        ax.text(k, v + ymax * 0.02, f"{v:.4f}", ha="center", fontsize=9)
    ax.set_xticks(xs)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("P(X = x)")
    ax.set_ylim(0, ymax)
    ax.text(xs[-1], ymax * 0.85, note, fontsize=10, ha="right")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=200)

p, q = 0.7, 0.3
xs = list(range(1, 7))
bars(xs, [q ** (k - 1) * p for k in xs], 3, "Attempt on which the first successful triage occurs, X",
     "Dark bar: P(X = 3) = 0.0630", "fig1_geometric.png", 0.8)

r, b, n = 5, 15, 4
xs = list(range(0, 5))
bars(xs, [comb(r, k) * comb(b, n - k) / comb(r + b, n) for k in xs], 2,
     "Number of flu patients among the 4 selected, X",
     "Dark bar: P(X = 2) = 0.2167", "fig2_hypergeometric.png", 0.55)
print("done")
