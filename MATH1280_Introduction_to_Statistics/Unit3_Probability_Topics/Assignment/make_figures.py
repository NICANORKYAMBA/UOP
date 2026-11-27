"""Venn and tree diagrams for the MATH 1280 Unit 3 assignment (150 students, L and T workshops)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

OUT = Path(__file__).parent / "figures"
OUT.mkdir(exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Serif"

# Figure 1: Venn diagram
fig, ax = plt.subplots(figsize=(7, 4.4))
ax.add_patch(Rectangle((0, 0), 10, 6.2, fill=False, lw=1.5))
ax.add_patch(Circle((3.8, 3.0), 2.3, color="#4C72B0", alpha=0.35, lw=1.5, ec="#2b4a7a"))
ax.add_patch(Circle((6.2, 3.0), 2.3, color="#DD8452", alpha=0.35, lw=1.5, ec="#9c5225"))
ax.text(0.3, 0.45, "S = 150 students", fontsize=11, va="center")
ax.text(2.4, 5.55, "Leadership (L)\nn = 70, P(L) = 0.467", ha="center", fontsize=10.5)
ax.text(7.6, 5.55, "Team Building (T)\nn = 80, P(T) = 0.533", ha="center", fontsize=10.5)
for x, n, lab in [(2.75, 20, "L only"), (5.0, 50, "L and T"), (7.25, 30, "T only")]:
    ax.text(x, 3.15, str(n), ha="center", fontsize=17, weight="bold")
    ax.text(x, 2.55, f"{lab}\n{n}/150 = {n/150:.3f}", ha="center", fontsize=9.5)
ax.text(9.0, 0.45, "Neither: 50\n50/150 = 0.333", ha="center", fontsize=9.5)
ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.1, 6.3); ax.axis("off")
fig.tight_layout(); fig.savefig(OUT / "fig1_venn.png", dpi=200); plt.close(fig)

# Figure 2: tree diagram (first L, then T given L)
fig, ax = plt.subplots(figsize=(7.5, 4.8))
root = (0.3, 3)
first = {"L": (3.0, 4.6, "70/150 = 0.467"), "L'": (3.0, 1.4, "80/150 = 0.533")}
second = {
    "L": [("T", 6.0, 5.4, "50/70 = 0.714", "P(L and T) = 50/150 = 0.333"), ("T'", 6.0, 3.8, "20/70 = 0.286", "P(L and T') = 20/150 = 0.133")],
    "L'": [("T", 6.0, 2.2, "30/80 = 0.375", "P(L' and T) = 30/150 = 0.200"), ("T'", 6.0, 0.6, "50/80 = 0.625", "P(L' and T') = 50/150 = 0.333")],
}
ax.text(*root, "Start", ha="right", va="center", fontsize=10)
for k, (x, y, p) in first.items():
    ax.plot([root[0] + 0.1, x - 0.25], [root[1], y], color="black", lw=1.2)
    ax.text(x, y, k, ha="center", va="center", fontsize=12, weight="bold")
    ax.text((root[0] + x) / 2 - 0.6, (root[1] + y) / 2 + (0.25 if y > 3 else -0.45), p, ha="center", fontsize=10)
    for t, x2, y2, p2, res in second[k]:
        ax.plot([x + 0.3, x2 - 0.25], [y, y2], color="black", lw=1.2)
        ax.text(x2, y2, t, ha="center", va="center", fontsize=12, weight="bold")
        ax.text((x + x2) / 2 - 0.3, (y + y2) / 2 + (0.32 if y2 > y else -0.5), p2, ha="center", fontsize=10)
        ax.text(x2 + 0.4, y2, res, va="center", fontsize=10)
ax.text(8.3, -0.2, "Total = 150/150 = 1", ha="center", fontsize=10, style="italic")
ax.set_xlim(-0.5, 10.5); ax.set_ylim(-0.5, 6); ax.axis("off")
fig.tight_layout(); fig.savefig(OUT / "fig2_tree.png", dpi=200); plt.close(fig)
print("ok")
