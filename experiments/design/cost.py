"""API cost estimate for EXPERIMENT_PROTOCOL.md. Token counts per call are assumptions, not measurements.

Prices are USD per million tokens (input, output), checked 2026-12-10. Batch processing halves them.
"""
PRICES = {"Claude Haiku 5.5": (.10, .50), "Claude Sonnet 5.6": (2, 10), "Claude Opus 5.6": (4, 20)}
DECISION = (8000, 500)
OBSERVE = (3000, 300)
REPS = 5


def show(name, decisions, observes):
    tokens = [decisions * d + observes * o for d, o in zip(DECISION, OBSERVE)]
    print(f"{name}: {decisions:,} decisions, {observes:,} observe/reflect calls")
    for model, price in PRICES.items():
        usd = sum(t / 1e6 * p for t, p in zip(tokens, price))
        print(f"  {model:18} ${usd:8,.0f}   batch ${usd / 2:7,.0f}")


if __name__ == "__main__":
    # Pilot: 24 pairs, 8 own-trait scenes; B1 T1 S1 G1 plus B0; histories 1 and 3 observed.
    show("Pilot", 48 * 8 * REPS * 4 + 32 * REPS, 48 * 2 * 20 * REPS)
    # Test A: 48 pairs, 24 own-trait + 8 control scenes for B1 B2 T1 S1 G1; second history for
    # T1 S1 G1; B0 screen of 96 scenes x 20; three histories of 20 events observed per person.
    people = 96
    show("Test A", people * 32 * REPS * 5 + people * 24 * REPS * 3 + 96 * 20, people * 3 * 20 * REPS)
    # Test B: 4 branches x 3 forks x G2 G2S G2N; 3 time points x 16 scenes; 20 events + 5 reflections.
    forks = people * 4 * 3 * 3
    show("Test B (rough)", forks * 48, forks * 25)
