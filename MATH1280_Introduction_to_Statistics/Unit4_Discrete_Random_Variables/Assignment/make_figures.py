"""Binomial distribution chart for the MATH 1280 Unit 4 assignment (n = 10, p = 0.9)."""
from math import comb
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Serif"
n, p = 10, 0.9
xs = list(range(n + 1))
ps = [comb(n, k) * p**k * (1 - p)**(n - k) for k in xs]
colors = ["#2f6db0" if k >= 8 else "#b9c7d8" for k in xs]
fig, ax = plt.subplots(figsize=(7, 3.8))
bars = ax.bar(xs, ps, color=colors, edgecolor="black", linewidth=0.6)
for k in (8, 9, 10):
    ax.text(k, ps[k] + 0.01, f"{ps[k]:.4f}", ha="center", fontsize=9)
ax.set_xticks(xs)
ax.set_xlabel("Number of loaves meeting the standard, X")
ax.set_ylabel("P(X = x)")
ax.set_ylim(0, 0.45)
ax.text(1.0, 0.36, "Dark bars: P(X ≥ 8) = 0.9298", fontsize=10)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(Path(__file__).parent / "figures" / "fig1_binomial_n10.png", dpi=200)
