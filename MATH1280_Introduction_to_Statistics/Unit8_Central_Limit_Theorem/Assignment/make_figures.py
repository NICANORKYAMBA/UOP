"""Figure 1: sampling distributions of the 30-day mean and the 30-day sum of Pushkar daily revenue, with the areas used in the assignment shaded."""
from math import sqrt
from pathlib import Path
from statistics import NormalDist
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).parent
mu, sd, n = 3.7, 0.52, 30
mean_d = NormalDist(mu, sd / sqrt(n)); sum_d = NormalDist(n * mu, sqrt(n) * sd)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, axes = plt.subplots(1, 2, figsize=(9, 3.4))
# (a) sample mean
ax = axes[0]; se = mean_d.stdev
xs = [mu - 3.6 * se + i * 7.2 * se / 1000 for i in range(1001)]
ax.plot(xs, [mean_d.pdf(x) for x in xs], color="black", lw=1.2)
sel = [x for x in xs if 3.5 <= x <= 3.8]
ax.fill_between(sel, [mean_d.pdf(x) for x in sel], color="#2F6E73", alpha=.45)
for c in (3.5, 3.8): ax.vlines(c, 0, mean_d.pdf(c), color="#2F6E73", lw=1.2)
ax.vlines(mu, 0, mean_d.pdf(mu), color="grey", ls="--", lw=.8)
ax.set_title("(a) Mean of 30 days: 3.5 < x\u0304 < 3.8", fontsize=11)
ax.set_xlabel("Sample mean revenue (million INR)"); ax.set_ylabel("Density")
ax.text(0.03, 0.95, "P = 0.8357\nz = -2.11 to 1.05\nSE = 0.0949", transform=ax.transAxes, ha="left", va="top", fontsize=9)
# (b) sample sum
ax = axes[1]; ss = sum_d.stdev; m = sum_d.mean
xs = [m - 3.6 * ss + i * 7.2 * ss / 1000 for i in range(1001)]
ax.plot(xs, [sum_d.pdf(x) for x in xs], color="black", lw=1.2)
sel = [x for x in xs if x <= 110]
ax.fill_between(sel, [sum_d.pdf(x) for x in sel], color="#B23A48", alpha=.45)
ax.vlines(110, 0, sum_d.pdf(110), color="#B23A48", lw=1.2); ax.vlines(m, 0, sum_d.pdf(m), color="grey", ls="--", lw=.8)
ax.set_title("(b) Sum of 30 days: \u03a3x < 110", fontsize=11)
ax.set_xlabel("Total revenue of 30 days (million INR)")
ax.text(0.97, 0.95, "P = 0.3632\nz = -0.35\nSD = 2.848", transform=ax.transAxes, ha="right", va="top", fontsize=9)
fig.tight_layout(); fig.savefig(HERE / "figures/fig1_clt_mean_sum.png", dpi=200)
