"""Figure 1: N(3000, 500) income curve with the two areas used in the assignment shaded."""
from pathlib import Path
from statistics import NormalDist
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).parent; d = NormalDist(3000, 500)
xs = [1000 + i * 4 for i in range(1001)]; ys = [d.pdf(x) for x in xs]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, axes = plt.subplots(1, 2, figsize=(9, 3.4), sharey=True)
for ax, cut, col, title, lab, tx, ha in [
    (axes[0], 2500, "#B23A48", "(a) Income below $2,500", "P(X < 2500) = 0.15866\n(z = -1.00)", 0.97, "right"),
    (axes[1], 3500, "#2F6E73", "(b) Income at or below $3,500", "P(X < 3500) = 0.84134\n(z = 1.00,\n84th percentile)", 0.03, "left")]:
    ax.plot(xs, ys, color="black", lw=1.2)
    ax.fill_between([x for x in xs if x <= cut], [d.pdf(x) for x in xs if x <= cut], color=col, alpha=.45)
    ax.axvline(3000, color="grey", ls="--", lw=.8); ax.axvline(cut, color=col, lw=1.2)
    ax.set_title(title, fontsize=11); ax.set_xlabel("Household income ($)")
    ax.text(tx, 0.95, lab, transform=ax.transAxes, ha=ha, va="top", fontsize=9)
    ax.set_xticks([1500, 2000, 2500, 3000, 3500, 4000, 4500])
    ax.set_xticklabels(["1,500\n(z=-3)", "2,000\n(-2)", "2,500\n(-1)", "3,000\n(0)", "3,500\n(1)", "4,000\n(2)", "4,500\n(3)"], fontsize=8)
axes[0].set_ylabel("Density")
fig.tight_layout(); fig.savefig(HERE / "figures/fig1_income_areas.png", dpi=200)
