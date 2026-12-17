"""Figures for the Unit 6 airport check-in assignment."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = "figures/"
plt.rcParams.update({"font.family": "serif", "font.size": 11})

# Figure 1: X ~ U(5, 15), shade 7 < x < 10
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.plot([0, 5], [0, 0], color="black")
ax.plot([5, 15], [0.1, 0.1], color="#1f4e79", lw=2.5, label="f(x) = 1/10")
ax.plot([15, 20], [0, 0], color="black")
ax.vlines([5, 15], 0, 0.1, colors="#1f4e79", linestyles="dotted")
ax.fill_between([7, 10], 0, 0.1, color="#f4a261", alpha=0.8,
                label="P(7 < X < 10) = 3 × 0.1 = 0.30")
ax.set_xlim(0, 20); ax.set_ylim(0, 0.14)
ax.set_xticks([0, 5, 7, 10, 15, 20])
ax.set_xlabel("Check-in time x (minutes)"); ax.set_ylabel("Density f(x)")
ax.legend(loc="upper right", frameon=False)
fig.tight_layout(); fig.savefig(OUT + "fig1_uniform.png", dpi=200)

# Figure 2: X ~ Exp(0.1), shade 0 < x < 5
x = np.linspace(0, 40, 400)
f = 0.1 * np.exp(-0.1 * x)
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.plot(x, f, color="#1f4e79", lw=2.5, label="f(x) = 0.1e^(−0.1x)")
xs = np.linspace(0, 5, 100)
ax.fill_between(xs, 0, 0.1 * np.exp(-0.1 * xs), color="#f4a261", alpha=0.8,
                label="P(X < 5) = 1 − e^(−0.5) ≈ 0.3935")
ax.axvline(10, color="gray", ls="--", lw=1)
ax.text(10.5, 0.085, "mean μ = 10", color="gray")
ax.set_xlim(0, 40); ax.set_ylim(0, 0.11)
ax.set_xlabel("Time to reach the gate x (minutes)"); ax.set_ylabel("Density f(x)")
ax.legend(loc="upper right", frameon=False)
fig.tight_layout(); fig.savefig(OUT + "fig2_exponential.png", dpi=200)
