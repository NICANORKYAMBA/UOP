"""Plots the SNMPv3 polls in tests/snmp_results.txt: inbound rate (ifHCInOctets deltas)
and the agent-side probe results (loss %, average RTT) reported through NET-SNMP-EXTEND-MIB."""
import re
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
rows = [l for l in (HERE / "tests/snmp_results.txt").read_text().splitlines() if "poll" in l and "in_rate" in l]
phase, rate, loss, rtt = [], [], [], []
for l in rows:
    phase.append(l.split()[0]); rate.append(float(re.search(r"in_rate=\s*([\d.]+)", l).group(1)))
    loss.append(float(re.search(r"loss_pct=(\d+)", l).group(1))); rtt.append(float(re.search(r"rtt_avg_ms=([\d.]+)", l).group(1)))
x = list(range(1, len(rows) + 1))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, ax = plt.subplots(3, 1, figsize=(7.5, 6.2), sharex=True)
for a, y, lab, col in zip(ax, [rate, loss, rtt], ["Inbound rate (Mbit/s)", "Probe loss (%)", "Probe RTT (ms)"], ["#2F6E73", "#B23A48", "#D98E04"]):
    a.plot(x, y, marker="o", color=col); a.set_ylabel(lab); a.grid(alpha=.3)
names = ["baseline", "congestion", "loss15", "latency", "recovered"]
labels = {"baseline": "Baseline", "congestion": "Congestion\n(20 Mbit/s shaper)", "loss15": "15% loss\ninjected", "latency": "150 ms delay\ninjected", "recovered": "Faults\nremoved"}
for n in names:
    idx = [i + 1 for i, p in enumerate(phase) if p == n]
    for a in ax: a.axvspan(idx[0] - .5, idx[-1] + .5, color="grey", alpha=.07 if names.index(n) % 2 else 0)
    ax[0].text((idx[0] + idx[-1]) / 2, max(rate) * 1.08, labels[n], ha="center", va="bottom", fontsize=8.5)
ax[0].set_ylim(0, max(rate) * 1.45); ax[2].set_xlabel("SNMPv3 poll number (about 6 s apart)"); ax[2].set_xticks(x)
fig.tight_layout(); fig.savefig(HERE / "figures/fig1_snmp_polls.png", dpi=200)
