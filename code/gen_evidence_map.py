#!/usr/bin/env python3
"""Regenerate paper/figures/fig_evidence_map.pdf from data/studies.csv.

Replaces the session-bound figure generator: a count matrix of the seven
evidence axes by stratum of proximity, with peer-review status and the
additions of rounds 2 and 3. Shading scales with the count.
"""

import csv
import os
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(os.environ.get("RSI_ROOT", Path(__file__).resolve().parents[1]))
S = list(csv.DictReader(open(ROOT / "data/studies.csv")))

AXES = {1: "1. Self-modifying systems", 2: "2. AI R&D capability",
        3: "3. Data and weight loops", 4: "4. Verification, reward hacking",
        5: "5. Known limits of LLMs", 6: "6. Formal limits",
        7: "7. Economics of feedback"}
STRATA = ["D", "I", "C", "T", "M"]
COLS = STRATA + ["peer\nconf.", "not\nconf.", "R2", "R3", "total"]

rows = []
for a in range(1, 8):
    R = [r for r in S if r["axis"] == str(a)]
    st = Counter(r["stratum"] for r in R)
    peer = sum(r["peer_reviewed"] == "yes" for r in R)
    rows.append([st.get(s, 0) for s in STRATA] +
                [peer, len(R) - peer,
                 sum(r["round"] == "2" for r in R),
                 sum(r["round"] == "3" for r in R), len(R)])
tot = [sum(rows[i][j] for i in range(7)) for j in range(len(COLS))]

fig, ax = plt.subplots(figsize=(10.5, 4.0))
ax.set_xlim(0, len(COLS))
ax.set_ylim(0, 8)
ax.invert_yaxis()
ax.axis("off")
vmax = max(max(r[:5]) for r in rows)
for i, row in enumerate(rows + [tot]):
    is_total = i == 7
    for j, v in enumerate(row):
        shade = 1.0 if is_total or v == 0 else max(0.45, 1.0 - 0.55 * v / vmax)
        color = "#ffffff" if is_total else (shade, shade, shade)
        ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=color,
                                   edgecolor="#999999", linewidth=0.6))
        if v or is_total:
            ax.text(j + 0.5, i + 0.55, str(v), ha="center", va="center",
                    fontsize=9, fontweight="bold" if is_total else "normal")
    label = "All axes" if is_total else AXES[i + 1]
    ax.text(-0.15, i + 0.55, label, ha="right", va="center", fontsize=9,
            fontweight="bold" if is_total else "normal")
for j, c in enumerate(COLS):
    ax.text(j + 0.5, -0.25, c, ha="center", va="bottom", fontsize=9)
ax.plot([0, len(COLS)], [7, 7], color="#333333", linewidth=1.0)
ax.plot([5, 5], [0, 8], color="#333333", linewidth=0.8)
ax.plot([7, 7], [0, 8], color="#333333", linewidth=0.8)
ax.plot([9, 9], [0, 8], color="#333333", linewidth=0.8)
plt.tight_layout()
out = ROOT / "paper/figures/fig_evidence_map.pdf"
fig.savefig(out, bbox_inches="tight")
print(f"wrote {out} (n = {tot[-1]})")
