# ADR 0001: Add text with the same information and a sham state to what G1 and G2 are compared with

- Status: proposed (2026-12-26)
- To decide: whether to compare only the 5 groups B0 to G2, or to add controls.

**Proposal**: add 4 groups. T1 (passes the same information as G1 as text), S1 (a state from an unrelated history), G2S (reflection from an unrelated branch), G2N (no reflection).

**Reasons**: the 5 groups only add content one after another, so even if G1 wins we cannot tell whether it is because it knows more, because the context is longer, or because it made up for retrieval misses. In another study that added a state, of the improvement of +32 to +67 points on 60 selected scenes, only +15 to +32 points could be called the contribution of structure compared with a control matched for length and cost, and in another evaluation it was −5 to +5 points (D06). That control passes relevant content without structure and is close to T1. There is no precedent of the same form for S1.

**Alternatives**:
- Go ahead with the 5 groups. Cheap, but the results cannot be interpreted.
- Put another person's state into S1. This was the first idea, but we dropped it because cues of the opposite personality would get mixed in and make S1 unfairly weak.
- Separate a group with only re-presentation and a group with only the full history. This shows in detail what worked, but costs rise, and power falls under the condition of beating all of them. We combine them into T1 and separate them later only if G1 wins.

**Disadvantages**: more cost and implementation. T1 is a very strong opponent, so it becomes more likely that G1 cannot win. Even so, if text is enough it is better not to build the mechanism.

**When to reconsider**: if the pilot shows that the lengths of T1 and G1 cannot be matched within ±5%.
