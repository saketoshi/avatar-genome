# ADR 0004: Hold traits in 5 levels, and limit change to 1 level grounded in events

- Status: proposed (2026-12-26)

**Proposal**: traits have 5 levels, low, somewhat low, middle, somewhat high and high, plus "unknown". `mixed` is treated as middle, but the original label is kept. An update needs 3 or more different events, moves 1 level at a time, and stays within 1 level in total from the initial value. What moves is mainly preferences, beliefs and goals.

**Reasons**:
- The input source, personality-insight, gives judgments that have order only; turning them into numbers creates precision without grounds.
- Human personality moves only about b=0.05 on average even with life events (A14).
- LLMs change their personality answers by about the same amount even for events whose direction of change is not known in people (C04).

**Disadvantages**: with 5 levels, small changes cannot be seen. The 3 events and 1 level are provisional values, not numbers taken directly from the literature.

**Precedent**: JPAF (C23) already implements update rules with a fixed step and threshold. Bounded updating itself is not new.

**When to reconsider**: when trial B has many cases where behavior changed but the trait level did not move.
