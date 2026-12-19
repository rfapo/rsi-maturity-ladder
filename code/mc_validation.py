#!/usr/bin/env python3
"""Monte Carlo validation of the ladder's classification rules (L2-L4).

Generates trajectories with known behaviour, applies the framework's
statistical tests, and records false positives, power and
regime-classification accuracy, under the cumulative tests (L3 requires L2
and all increments positive; L4 requires L3 and strictly increasing
increments) and under non-cumulative variants, to show what cumulativity
changes. Internal result keys keep the historical labels v2 (non-cumulative)
and v3 (cumulative).

Model
-----
True improver advantage D(k), k = 1..K, with D(0) = 0. Each simulated
experiment observes R independent runs:  Dhat_r(k) = D(k) + eps_r(k),
eps_r ~ N(0, sigma^2) with AR(1) correlation rho across generations.
delta = 1 is the pre-declared margin; sigma is expressed in units of delta.

Tests (alpha = 0.05, one-sided, t with R-1 df)
----------------------------------------------
L2 : t-test of D(k*) > delta at the pre-declared primary generation k* = K
     (multiplicity-free, as Section 2 of the paper requires).
L3 : v3 = L2 passes AND an intersection-union test rejects: for EVERY k <= K
     the one-sided t-test of g_k > 0 rejects at alpha.
     v2 = the intersection-union test alone (no L2 requirement).
L4 : v3 = L3(v3) passes AND for every k < K the one-sided t-test of
     g_{k+1} - g_k > 0 rejects at alpha.
     v2 = the second-difference tests alone (no lower level required).

Scenarios (expected outcome in parentheses, from the review's table)
--------------------------------------------------------------------
null_selection      D(k) = 0: selection among equivalent proposals
                    (no level beyond nominal error).
product_only        product improves, improver does not: D(k) = 0
                    (L1 story; no L2).
single_gain         D jumps to 2*delta at k=1, flat after (L2, not L3).
vanishing_sub_delta g_k > 0 always but D(K) = 0.5*delta < delta
                    (the review's case A: non-cumulative L3 fires; cumulative must not).
persistent          g_k = const > 0, D(K) = 3*delta (L2+L3, not L4).
accelerated         g_k strictly increasing, D(K) approx 4*delta (L2+L3+L4).
shrinking_losses    D(k) = -(0.4, 0.7, 0.9, 1.0, ...) scaled over K: losses
                    shrink, increments increase while D deteriorates
                    (the review's case B: the bare L4 inequality holds; the
                    cumulative tests must never call it acceleration).
boundary_delta      D(k) = delta exactly, flat: the boundary of the L2
                    composite null (the empirical L2 rate is the type-I
                    error at the boundary; intended classification: none).
one_flat_increment  increments positive except one exactly zero, D(K) =
                    3*delta: the boundary of the strict-L3 null (intended:
                    L2, never L3).
bounded_scale       the accelerated trajectory squashed by a ceiling at
                    4.5*delta: increments shrink near the ceiling, so L4 on
                    the raw scale is expected to fail (the scale caveat).

Deterministic: seeded RNG, stdlib only. Writes results/mc_validation.json
and prints a summary table.
"""

import json
import math
import os
import random
from pathlib import Path

ROOT = Path(os.environ.get("RSI_ROOT", Path(__file__).resolve().parents[1]))
ALPHA = 0.05
DELTA = 1.0
N_SIM = 2000
SEED = 20261218

# one-sided t critical values at alpha = 0.05, df 1..30 (standard tables)
T_CRIT = {1: 6.3138, 2: 2.9200, 3: 2.3534, 4: 2.1318, 5: 2.0150, 6: 1.9432,
          7: 1.8946, 8: 1.8595, 9: 1.8331, 10: 1.8125, 11: 1.7959,
          12: 1.7823, 13: 1.7709, 14: 1.7613, 15: 1.7531, 19: 1.7291,
          29: 1.6991, 30: 1.6973}


def t_crit(df: int) -> float:
    if df in T_CRIT:
        return T_CRIT[df]
    keys = sorted(T_CRIT)
    for k in keys:
        if df < k:
            return T_CRIT[k]
    return 1.645


# ------------------------------------------------------------- scenarios

def trajectory(name: str, K: int) -> list[float]:
    """True D(k) for k = 1..K, in units of delta."""
    if name in ("null_selection", "product_only"):
        return [0.0] * K
    if name == "single_gain":
        return [2.0 * DELTA] * K
    if name == "vanishing_sub_delta":
        # positive, geometrically shrinking increments summing to 0.5*delta
        total, q = 0.5 * DELTA, 0.6
        inc0 = total * (1 - q) / (1 - q ** K)
        D, acc = [], 0.0
        for k in range(K):
            acc += inc0 * q ** k
            D.append(acc)
        return D
    if name == "persistent":
        return [3.0 * DELTA * (k + 1) / K for k in range(K)]
    if name in ("accelerated", "bounded_scale"):
        # quadratic growth: increments increase linearly
        D = [4.0 * DELTA * ((k + 1) / K) ** 2 for k in range(K)]
        if name == "bounded_scale":
            cap = 4.5 * DELTA
            D = [cap * (1 - math.exp(-d / (0.55 * cap))) for d in D]
        return D
    if name == "boundary_delta":
        return [DELTA] * K
    if name == "one_flat_increment":
        inc = [3.0 * DELTA / (K - 1)] * K
        inc[K // 2] = 0.0
        D, acc = [], 0.0
        for g in inc:
            acc += g
            D.append(acc)
        # rescale so D(K) = 3*delta despite the zero increment
        scale = 3.0 * DELTA / D[-1]
        return [d * scale for d in D]
    if name == "shrinking_losses":
        # the review's case B, scaled over K: D worsens, increments increase
        base = [-0.4, -0.7, -0.9, -1.0]
        if K <= len(base):
            return [b * DELTA for b in base[:K]]
        out = [b * DELTA for b in base]
        while len(out) < K:
            out.append(out[-1])  # losses stop shrinking at -1.0
        return out
    raise ValueError(name)


SCENARIOS = ["null_selection", "product_only", "boundary_delta",
             "single_gain", "vanishing_sub_delta", "one_flat_increment",
             "persistent", "accelerated", "shrinking_losses",
             "bounded_scale"]

# expected classification under the corrected (v3) rules
EXPECTED = {"null_selection": "none", "product_only": "none",
            "boundary_delta": "none", "single_gain": "L2",
            "vanishing_sub_delta": "none", "one_flat_increment": "L2",
            "persistent": "L3", "accelerated": "L4",
            "shrinking_losses": "none", "bounded_scale": "L3"}


# ------------------------------------------------------------- simulation

def simulate_once(rng: random.Random, D: list[float], R: int,
                  sigma: float, rho: float) -> dict:
    K = len(D)
    runs = []
    for _ in range(R):
        eps, prev = [], rng.gauss(0.0, sigma)
        eps.append(prev)
        innov = sigma * math.sqrt(max(1.0 - rho * rho, 1e-12))
        for _ in range(1, K):
            prev = rho * prev + rng.gauss(0.0, innov)
            eps.append(prev)
        runs.append([D[k] + eps[k] for k in range(K)])

    def one_sided(values: list[float], threshold: float) -> bool:
        n = len(values)
        mean = sum(values) / n
        var = sum((v - mean) ** 2 for v in values) / (n - 1)
        se = math.sqrt(var / n)
        if se == 0:
            return mean > threshold
        return (mean - threshold) / se > t_crit(n - 1)

    # L2 at the pre-declared primary generation k* = K
    l2 = one_sided([r[K - 1] for r in runs], DELTA)
    # increments per run
    g = [[r[0]] + [r[k] - r[k - 1] for k in range(1, K)] for r in runs]
    iut_l3 = all(one_sided([g[r][k] for r in range(R)], 0.0) for k in range(K))
    sec = all(one_sided([g[r][k + 1] - g[r][k] for r in range(R)], 0.0)
              for k in range(K - 1))
    return {"L2": l2,
            "L3_v3": l2 and iut_l3, "L3_v2": iut_l3,
            "L4_v3": l2 and iut_l3 and sec, "L4_v2": sec}


def classify(flags: dict, rules: str) -> str:
    if flags[f"L4_{rules}"]:
        return "L4"
    if flags[f"L3_{rules}"]:
        return "L3"
    if flags["L2"]:
        return "L2"
    return "none"


def run_config(label: str, R: int, K: int, sigma: float, rho: float) -> dict:
    rng = random.Random(f"{SEED}/{label}")
    out = {"label": label, "R": R, "K": K, "sigma_over_delta": sigma,
           "rho": rho, "n_sim": N_SIM, "scenarios": {}}
    for name in SCENARIOS:
        D = trajectory(name, K)
        counts = {"L2": 0, "L3_v3": 0, "L3_v2": 0, "L4_v3": 0, "L4_v2": 0}
        correct = 0
        for _ in range(N_SIM):
            flags = simulate_once(rng, D, R, sigma, rho)
            for key in counts:
                counts[key] += flags[key]
            if classify(flags, "v3") == EXPECTED[name]:
                correct += 1
        out["scenarios"][name] = {
            "rate": {k: round(v / N_SIM, 4) for k, v in counts.items()},
            "expected_v3": EXPECTED[name],
            "v3_classification_accuracy": round(correct / N_SIM, 4),
        }
    return out


BASE = dict(R=5, K=10, sigma=1.0, rho=0.0)
VARIANTS = [("base", {}), ("runs3", {"R": 3}), ("runs10", {"R": 10}),
            ("horizon5", {"K": 5}), ("horizon20", {"K": 20}),
            ("noise_low", {"sigma": 0.5}), ("noise_high", {"sigma": 2.0}),
            ("noise_vlow", {"sigma": 0.1}), ("noise_tiny", {"sigma": 0.02}),
            ("autocorr", {"rho": 0.5})]


def rule_on_truth(K: int) -> dict:
    """The v2 and v3 rules applied to the noise-free trajectories: the
    deterministic demonstration of the review's cases A and B."""
    out = {}
    for name in SCENARIOS:
        D = trajectory(name, K)
        g = [D[0]] + [D[k] - D[k - 1] for k in range(1, K)]
        l2 = D[K - 1] > DELTA
        l3_v2 = all(x > 0 for x in g)
        l4_v2 = all(g[k + 1] > g[k] for k in range(K - 1))
        l3_v3 = l2 and l3_v2
        l4_v3 = l3_v3 and l4_v2
        out[name] = {"L2": l2, "L3_v2": l3_v2, "L3_v3": l3_v3,
                     "L4_v2_inequality": l4_v2, "L4_v3": l4_v3,
                     "expected_v3": EXPECTED[name]}
    return out


def main() -> None:
    results = {"alpha": ALPHA, "delta": DELTA, "seed": SEED,
               "n_sim": N_SIM,
               "rule_on_truth_K10": rule_on_truth(10),
               "rule_on_truth_K4": rule_on_truth(4),
               "configs": []}
    for label, override in VARIANTS:
        cfg = dict(BASE, **override)
        print(f"[{label}] R={cfg['R']} K={cfg['K']} "
              f"sigma={cfg['sigma']} rho={cfg['rho']}")
        results["configs"].append(
            run_config(label, cfg["R"], cfg["K"], cfg["sigma"], cfg["rho"]))
    (ROOT / "results").mkdir(exist_ok=True)
    path = ROOT / "results" / "mc_validation.json"
    path.write_text(json.dumps(results, indent=1))
    print(f"wrote {path}")

    print("\nRules applied to the TRUE trajectories (K=4, the review's cases):")
    print(f"{'scenario':<22}{'L2':>6}{'L3 v2':>7}{'L3 v3':>7}"
          f"{'L4v2-ineq':>10}{'L4 v3':>7}  expected")
    for name in SCENARIOS:
        r = results["rule_on_truth_K4"][name]
        print(f"{name:<22}{str(r['L2']):>6}{str(r['L3_v2']):>7}"
              f"{str(r['L3_v3']):>7}{str(r['L4_v2_inequality']):>10}"
              f"{str(r['L4_v3']):>7}  {EXPECTED[name]}")
    for label in ("base", "noise_tiny"):
        cfg = next(c for c in results["configs"] if c["label"] == label)
        print(f"\nStatistical tests, config '{label}' (R={cfg['R']}, "
              f"K={cfg['K']}, sigma={cfg['sigma_over_delta']}*delta, "
              f"rho={cfg['rho']}), {N_SIM} simulations per scenario:")
        print(f"{'scenario':<22}{'L2':>7}{'L3 v2':>8}{'L3 v3':>8}"
              f"{'L4 v2':>8}{'L4 v3':>8}  expected")
        for name in SCENARIOS:
            r = cfg["scenarios"][name]["rate"]
            print(f"{name:<22}{r['L2']:>7.3f}{r['L3_v2']:>8.3f}"
                  f"{r['L3_v3']:>8.3f}{r['L4_v2']:>8.3f}{r['L4_v3']:>8.3f}"
                  f"  {EXPECTED[name]}")


if __name__ == "__main__":
    main()
