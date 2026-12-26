"""Trait difference from choice logs. Cells are pair x scene; repeats are collapsed to proportions first."""
from collections import defaultdict
from math import sqrt
from statistics import NormalDist

SMALLEST = 10.0  # points; provisional, the project owner decides


def t_quantile(p, df):
    """Cornish-Fisher expansion; within 0.01 of the exact value for df >= 5 at p = .975."""
    z = NormalDist().inv_cdf(p)
    return (z + (z**3 + z) / (4 * df) + (5 * z**5 + 16 * z**3 + 3 * z) / (96 * df**2)
            + (3 * z**7 + 19 * z**5 + 17 * z**3 - 15 * z) / (384 * df**3))


def trait_cells(results, keys, arm):
    """{(trait, pair, scene): keyed choice share of the high member minus the low member, in points}.

    Failed answers are left out of the share; failure rates are reported separately.
    """
    hits = defaultdict(list)
    for r in results:
        if r["arm"] == arm and r["choice"] is not None and r["scene"] in keys:
            hits[r["trait"], r["pair"], r["scene"], r["level"]].append(r["choice"] == keys[r["scene"]])
    share = {k: 100 * sum(v) / len(v) for k, v in hits.items()}
    return {k[:3]: share[k] - share[k[:3] + ("low",)] for k in share if k[3] == "high" and k[:3] + ("low",) in share}


def estimate(cells, level=.95):
    """Mean with a two-way clustered (pair and scene) interval. Traits are fixed strata."""
    by_trait = defaultdict(list)
    for (trait, _, _), v in cells.items():
        by_trait[trait].append(v)
    means = {t: sum(v) / len(v) for t, v in by_trait.items()}
    n = len(cells)
    sums = [defaultdict(float), defaultdict(float)]
    for (trait, pair, scene), v in cells.items():
        sums[0][trait, pair] += v - means[trait]
        sums[1][trait, scene] += v - means[trait]
    dof = [len(s) - len(means) for s in sums]
    if min(dof) < 1:
        raise ValueError("need at least two pairs and two scenes in a trait")
    one_way = [sum(x * x for x in s.values()) * len(s) / d for s, d in zip(sums, dof)]
    within = sum((v - means[k[0]]) ** 2 for k, v in cells.items())
    # The subtraction can go negative or too small; never report less than either one-way variance.
    se = sqrt(max(one_way[0] + one_way[1] - within, *one_way)) / n
    half = t_quantile((1 + level) / 2, min(dof)) * se
    mean = sum(cells.values()) / n
    return {"mean": mean, "low": mean - half, "high": mean + half, "se": se, "cells": n, "by_trait": means}


def contrast(a, b):
    if a.keys() != b.keys():
        raise ValueError("arms do not cover the same pair x scene cells")
    return {k: a[k] - b[k] for k in a}


def verdict(contrasts):
    """Three-way verdict of the protocol over all controls of one hypothesis."""
    wins = all(c["low"] > 0 for c in contrasts)
    small = any(c["high"] < SMALLEST for c in contrasts)
    return "real but small" if wins and small else "supported" if wins else "no meaningful difference" if small else "unclear"


def report(results, keys):
    arms = [a for a in ("B1", "T1", "S1", "G1") if any(r["arm"] == a for r in results)]
    cells = {a: trait_cells(results, keys, a) for a in arms}
    against = {b: estimate(contrast(cells["G1"], cells[b])) for b in ("T1", "S1")}
    failures, positions, top = {}, {}, {}
    for a in ["B0"] + arms:
        rows = [r for r in results if r["arm"] == a]
        got = [r["position"] for r in rows if r["position"] is not None]
        failures[a] = 100 * (len(rows) - len(got)) / len(rows) if rows else None
        positions[a] = [got.count(i) for i in range(5)]
    for scene in sorted({r["scene"] for r in results}):
        got = [r["choice"] for r in results if r["arm"] == "B0" and r["scene"] == scene and r["choice"] is not None]
        if got:
            top[scene] = 100 * max(map(got.count, got)) / len(got)
    return {"trait_difference": {a: estimate(cells[a]) for a in arms}, "g1_minus": against,
            "h2": verdict(list(against.values())), "failure_percent": failures, "position_counts": positions,
            "b0_top_choice_percent": top}
