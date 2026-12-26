# ADR 0003: Make the state transition a pure function and build a small experiment program ourselves

- Status: proposed (2026-12-26)

**Proposal**: Genome has only the pure function `step(individual, input, seed, now)` and JSON types. Model calls are made outside. The experiment program for R1 is small and built by us, and existing frameworks are kept to comparison.

| Candidate | License | Decision |
|---|---|---|
| Concordia | Apache-2.0 | Runner-up. Components are easy to attach and remove. Try it for about half a day at the start of R1, and switch to it if every prompt and token count can be recorded and the differences between groups can be expressed by the presence of components alone |
| Generative Agents | Apache-2.0 | Refer only to the retrieval formula. Old structure, hard to maintain |
| genagents | MIT | Comparison only. Based on interviews with real people |
| Letta | Apache-2.0 | Not used. The old server is retired. In the current letta-code, settings can remove most of the unwanted instruction text ([avatar-runtime's survey](https://github.com/saketoshi/avatar-runtime/pull/1)), but descriptions of memory blocks and other text remain, so the differences between groups cannot be narrowed to the added components alone |
| TinyTroupe | MIT | Refer to its persona JSON and how it saves responses |
| pyactr | GPL-3.0 | Not incorporated. The formulas we need are written from the literature |
| Soar | BSD-2-Clause | Not used. It needs hand-written rules and falls outside a comparison with the same LLM |

Licenses were checked on each GitHub page on 2026-12-26. The code has not been run yet.

**Reasons**: we want the only difference between groups to be the added component. Large frameworks add instruction text of their own, which can itself change behavior (C02). With a pure function we can replay from records and swap the model.

**Disadvantages**: faults in what we build get mixed into the results. Tests with a mock model and replay tests from records are mandatory in R1.
