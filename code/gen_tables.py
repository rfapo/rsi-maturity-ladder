#!/usr/bin/env python3
"""Regenerate the manuscript's data-driven tables from data/studies.csv.

Replaces the session-bound generators in code/provenance for the quantities
the manuscript quotes: paper/tables/numbers.tex (count macros),
paper/tables/corpus_counts.tex (per-axis counts) and
paper/tables/sensitivity.tex + data/sensitivity_direction_counts.csv
(direction counts under corpus restrictions). Audit constants that do not
derive from studies.csv (the verbatim-number audit, the publication audit of
v2) are kept as fixed macros here. Never edit those files by hand.
"""

import csv
import os
from collections import Counter
from pathlib import Path

ROOT = Path(os.environ.get("RSI_ROOT", Path(__file__).resolve().parents[1]))
S = list(csv.DictReader(open(ROOT / "data/studies.csv")))

def n(pred=lambda r: True):
    return sum(1 for r in S if pred(r))

# ------------------------------------------------------------- numbers.tex
dirs = Counter(r["direction"] for r in S)
strata = Counter(r["stratum"] for r in S)
rounds = Counter(r["round"] for r in S)
peer_by_round = Counter(r["round"] for r in S if r["peer_reviewed"] == "yes")
MACROS = [
    ("nIncl", len(S)),
    ("nRoundOne", rounds["1"]), ("nRoundTwo", rounds["2"]),
    ("nRoundThree", rounds["3"]),
    ("nSup", dirs["S"]), ("nMix", dirs["M"]), ("nAgn", dirs["A"]), ("nNeu", dirs["N"]),
    ("nStrD", strata["D"]), ("nStrI", strata["I"]), ("nStrC", strata["C"]),
    ("nStrT", strata["T"]), ("nStrM", strata["M"]),
    ("nPeer", n(lambda r: r["peer_reviewed"] == "yes")),
    ("nPeerOne", peer_by_round["1"]), ("nPeerTwo", peer_by_round["2"]),
    ("nPeerThree", peer_by_round["3"]),
    ("nPeerVone", 23),            # v1 grade-A count, historical constant
    ("nNumChecked", 130), ("nNumVerbatim", 124), ("nNumStudies", 44),  # v2 audit
    ("nNumCheckedExt", 103), ("nNumVerbatimExt", 99), ("nNumStudiesExt", 24),  # round-3 extension
    ("nRecent", n(lambda r: r["year"] == "2026")),
    ("nAxisOne", n(lambda r: r["axis"] == "1")),
    ("nAuditChecked", 39), ("nAuditFound", 26),   # v2 publication audit
    ("nAuditCheckedOne", 31), ("nAuditFoundOne", 18), ("nAuditFoundTwo", 8),
]
with open(ROOT / "paper/tables/numbers.tex", "w") as f:
    for name, val in MACROS:
        f.write("\\newcommand{\\%s}{%s}\n" % (name, val))

# ------------------------------------------------------- corpus_counts.tex
AXIS_TEX = {1: "Self-modifying systems", 2: r"AI R\&D capability and observed acceleration",
            3: "Data and weight loops", 4: "Verification and reward hacking",
            5: "Known limits of LLMs", 6: "Formal limits", 7: "Economics of feedback"}
lines = []
for a in range(1, 8):
    R = [r for r in S if r["axis"] == str(a)]
    st = Counter(r["stratum"] for r in R)
    lines.append("%d. %s & %d & %d & %d & %d & %d & %d & %d & %d & %d \\\\" % (
        a, AXIS_TEX[a], len(R),
        sum(r["round"] == "2" for r in R), sum(r["round"] == "3" for r in R),
        st["D"], st["I"], st["C"], st["T"], st["M"],
        sum(r["peer_reviewed"] == "yes" for r in R)))
lines.append("\\midrule")
st = strata
lines.append("All axes & %d & %d & %d & %d & %d & %d & %d & %d & %d \\\\" % (
    len(S), rounds["2"], rounds["3"], st["D"], st["I"], st["C"], st["T"], st["M"],
    n(lambda r: r["peer_reviewed"] == "yes")))
(ROOT / "paper/tables/corpus_counts.tex").write_text("\n".join(lines) + "\n")

# ---------------------------------------------------------- sensitivity
SCEN = [
    ("All included studies", lambda r: True),
    ("Round 1 only", lambda r: r["round"] == "1"),
    ("Round 2 additions only", lambda r: r["round"] == "2"),
    ("Round 3 additions only", lambda r: r["round"] == "3"),
    ("Experiments and measurements only", lambda r: r["evidence_type"] == "E"),
    ("Without laboratory reports and conceptual pieces",
     lambda r: r["evidence_type"] not in ("R", "C")),
    ("Direct and indirect strata only", lambda r: r["stratum"] in ("D", "I")),
    ("Direct stratum only", lambda r: r["stratum"] == "D"),
    ("Peer review confirmed", lambda r: r["peer_reviewed"] == "yes"),
    ("One study per experimental family",
     lambda r: r["family_representative"] == "yes"),
]
rows, tex = [], []
for name, pred in SCEN:
    R = [r for r in S if pred(r)]
    d = Counter(r["direction"] for r in R)
    rows.append({"scenario": name, "n": len(R), "supports": d["S"],
                 "mixed": d["M"], "against": d["A"], "neutral": d["N"]})
    tex.append("%s & %d & %d & %d & %d & %d \\\\" % (
        name, len(R), d["S"], d["M"], d["A"], d["N"]))
with open(ROOT / "data/sensitivity_direction_counts.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["scenario", "n", "supports", "mixed",
                                      "against", "neutral"])
    w.writeheader()
    w.writerows(rows)
(ROOT / "paper/tables/sensitivity.tex").write_text("\n".join(tex) + "\n")

print("regenerated numbers.tex, corpus_counts.tex, sensitivity")
for name, val in MACROS[:17]:
    print(f"  {name} = {val}")
