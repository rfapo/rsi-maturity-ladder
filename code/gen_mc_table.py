#!/usr/bin/env python3
"""Generate paper/tables/mc_validation.tex from results/mc_validation.json.
Never edit the numbers in the .tex by hand; rerun this after mc_validation.py."""

import json
import os
from pathlib import Path

ROOT = Path(os.environ.get("RSI_ROOT", Path(__file__).resolve().parents[1]))
R = json.loads((ROOT / "results/mc_validation.json").read_text())

NAMES = {"null_selection": "Selection among equivalent proposals",
         "product_only": "Product improves, improver does not",
         "boundary_delta": "True advantage exactly at $\\delta$ (null boundary)",
         "one_flat_increment": "One increment exactly zero (strict-L3 boundary)",
         "single_gain": "Single gain above $\\delta$, then flat",
         "vanishing_sub_delta": "Positive, vanishing increments below $\\delta$ (case A)",
         "persistent": "Constant positive increments",
         "accelerated": "Increasing increments",
         "shrinking_losses": "Shrinking losses (case B)",
         "bounded_scale": "Increasing increments under a score ceiling"}
ORDER = ["null_selection", "product_only", "boundary_delta", "single_gain",
         "vanishing_sub_delta", "one_flat_increment", "persistent",
         "accelerated", "shrinking_losses", "bounded_scale"]
EXP = {"none": "none", "L2": "L2", "L3": "L3", "L4": "L4"}


def mark(b: bool) -> str:
    return "\\textbf{yes}" if b else "no"


lines = []
# panel 1: rules applied to the true trajectories, K = 4
for name in ORDER:
    r = R["rule_on_truth_K4"][name]
    lines.append("%s & %s & %s & %s & %s & %s & %s \\\\" % (
        NAMES[name], mark(r["L2"]), mark(r["L3_v2"]), mark(r["L3_v3"]),
        mark(r["L4_v2_inequality"]), mark(r["L4_v3"]),
        EXP[r["expected_v3"]]))
(ROOT / "paper/tables/mc_truth.tex").write_text("\n".join(lines) + "\n")

# panel 2: statistical rejection rates, base and low-noise configs
lines = []
for label in ("base", "noise_tiny"):
    cfg = next(c for c in R["configs"] if c["label"] == label)
    lines.append("\\multicolumn{6}{@{}l}{\\emph{$\\sigma = %g\\,\\delta$, "
                 "$R=%d$ runs, $K=%d$, $\\rho=%g$}} \\\\" % (
                     cfg["sigma_over_delta"], cfg["R"], cfg["K"], cfg["rho"]))
    for name in ORDER:
        rate = cfg["scenarios"][name]["rate"]
        lines.append("%s & %.3f & %.3f & %.3f & %.3f & %s \\\\" % (
            NAMES[name], rate["L2"], rate["L3_v3"], rate["L4_v3"],
            rate["L4_v2"], EXP[R["rule_on_truth_K4"][name]["expected_v3"]]))
    if label == "base":
        lines.append("\\addlinespace")
(ROOT / "paper/tables/mc_rates.tex").write_text("\n".join(lines) + "\n")
print("wrote paper/tables/mc_truth.tex and paper/tables/mc_rates.tex")
