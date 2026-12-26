"""Sample-size check for the confirmatory contrasts in EXPERIMENT_PROTOCOL.md.

Outcome: keyed difference = P(keyed option | high persona) - P(keyed option | low persona).
Contrast: keyed difference in arm X minus arm Y, same persona pairs and scenes in both arms.
Every variance below is an assumption until the pilot measures it. Standard library only.
"""
import math
import random
import statistics
from itertools import product

TRAITS = 4
Z_ALPHA, Z_POWER = 1.960, 0.842


def se(pairs, scenes, reps, sd_pair, sd_scene, sd_cell, p):
    """pairs and scenes are totals over the four traits; pairs see only their own trait's scenes."""
    cells = pairs * scenes / TRAITS
    noise = 4 * p * (1 - p) / reps
    return math.sqrt(sd_pair**2 / pairs + sd_scene**2 / scenes + (sd_cell**2 + noise) / cells)


def simulate(pairs, scenes, reps, effect, sd_pair, sd_scene, sd_cell, p, runs=400, seed=1):
    """Share of runs in which a two-way clustered z test finds the effect."""
    rng = random.Random(seed)
    pp, ss = pairs // TRAITS, scenes // TRAITS
    noise = math.sqrt(4 * p * (1 - p) / reps)
    hits = 0
    for _ in range(runs):
        rows, cols, cells = [], [], []
        for _t in range(TRAITS):
            a = [rng.gauss(0, sd_pair) for _ in range(pp)]
            b = [rng.gauss(0, sd_scene) for _ in range(ss)]
            m = [[effect + a[i] + b[j] + rng.gauss(0, math.hypot(sd_cell, noise)) for j in range(ss)] for i in range(pp)]
            rows += [statistics.fmean(r) for r in m]
            cols += [statistics.fmean(c) for c in zip(*m)]
            cells += [x for r in m for x in r]
        mean = statistics.fmean(cells)
        v = (statistics.variance(rows) / len(rows) + statistics.variance(cols) / len(cols)
             - statistics.variance(cells) / len(cells))
        v = max(v, statistics.variance(cells) / len(cells))
        hits += abs(mean) / math.sqrt(v) > Z_ALPHA
    return hits / runs


def simulate_joint(pairs, scenes, reps, effect, sd_pair, sd_scene, sd_cell, p, alpha, runs=300, seed=2):
    """Power to beat both controls (T1 and S1) at once; the two contrasts share arm G1.

    Each arm carries half the contrast variance, so the contrasts correlate at about 0.5.
    Returns (one named contrast, both contrasts).
    """
    rng = random.Random(seed)
    crit = statistics.NormalDist().inv_cdf(1 - alpha / 2)
    pp, ss = pairs // TRAITS, scenes // TRAITS
    h = math.sqrt(.5)
    cell_sd = h * math.sqrt(sd_cell**2 + 4 * p * (1 - p) / reps)
    one = both = 0
    for _ in range(runs):
        arms = []
        for _arm in range(3):
            blocks = []
            for _t in range(TRAITS):
                a = [rng.gauss(0, h * sd_pair) for _ in range(pp)]
                b = [rng.gauss(0, h * sd_scene) for _ in range(ss)]
                blocks.append([[a[i] + b[j] + rng.gauss(0, cell_sd) for j in range(ss)] for i in range(pp)])
            arms.append(blocks)
        wins = []
        for control in (1, 2):
            rows, cols, cells = [], [], []
            for g, c in zip(arms[0], arms[control]):
                m = [[effect + x - y for x, y in zip(gr, cr)] for gr, cr in zip(g, c)]
                rows += [statistics.fmean(r) for r in m]
                cols += [statistics.fmean(k) for k in zip(*m)]
                cells += [x for r in m for x in r]
            v_cell = statistics.variance(cells) / len(cells)
            v = max(statistics.variance(rows) / len(rows) + statistics.variance(cols) / len(cols) - v_cell, v_cell)
            wins.append(statistics.fmean(cells) / math.sqrt(v) > crit)
        one += wins[0]
        both += all(wins)
    return one / runs, both / runs


if __name__ == "__main__":
    settings = {"optimistic": (.05, .10, .10), "middle": (.10, .15, .15), "pessimistic": (.15, .25, .20)}
    print("assumption pairs scenes reps  SE(pt)  detectable at 80% power (pt)")
    for (name, sd), (n, j, r) in product(settings.items(), [(16, 32, 5), (24, 48, 5), (24, 48, 10), (32, 64, 5), (48, 96, 5)]):
        s = se(n, j, r, *sd, .35)
        print(f"{name:11} {n:5} {j:6} {r:4} {100*s:7.1f} {100*(Z_ALPHA+Z_POWER)*s:7.1f}")
    print("simulated, middle assumption, 24 pairs, 48 scenes, 5 reps")
    for e in (0, .05, .10, .15):
        print(f"  true effect {100*e:3.0f} pt: detected {simulate(24, 48, 5, e, *settings['middle'], .35):.2f}")
    print("beating both controls at once, true effect 10 pt on each, alpha .05/3 (first Holm step)")
    for (name, sd), (n, j) in product(settings.items(), [(32, 64), (48, 96), (64, 128)]):
        one, both = simulate_joint(n, j, 5, .10, *sd, .35, .05 / 3)
        print(f"  {name:11} {n:3} pairs {j:4} scenes: one control {one:.2f}, both {both:.2f}")
    need = 10 / (1.645 + 1.282)
    print(f"standard error needed to show 'no change' within 10 pt with 80% power: {need:.1f} pt")
