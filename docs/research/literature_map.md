# Literature map (R0)

2026-12-26. 105 items in total were examined in 4 fields. The results and limits of each and what they imply for the plan are in the files for each field.

| Field | File | Main question |
|---|---|---|
| A Personality, values, motivation | [A_personality_motivation.md](literature/A_personality_motivation.md) | How much does human personality show in behavior, and how much does it change? |
| B Cognition, memory, emotion, relationships | [B_cognition_affect.md](literature/B_cognition_affect.md) | Which mechanisms can be tested? |
| C LLM personality and how to measure it | [C_llm_personality.md](literature/C_llm_personality.md) | Do personality instructions change choices? |
| D Agent architecture and open-source software | [D_agent_architecture.md](literature/D_agent_architecture.md) | What works for memory, reflection and spontaneous behavior? |

## Degree of confirmation

Of the 105 in total (counting some literature in two fields), the body was opened for 49, only the abstract or key points for 31, only the bibliographic record for 1, and 20 could not be opened. The remaining 4 overlap with field C.

- Pages were read through a summarizing tool. Some long papers were not read to the end. **Before citing numbers in papers or public material, they must be checked against the original.**
- For the 20 marked "unconfirmed", no results are written. They are not used as grounds for the design either.
- Another role checked the main points cited against the originals. 87 items matched, and 13 had minor errors that were corrected. For 19 items the original could not be opened and they could not be checked. These 19 include items whose agreement was seen only in an abstract or summary.
- Papers before peer review (preprints) are stated as such.

## Findings that changed the plan

1. **The closest precedent shows almost no difference.** Between PMM, which adds modules for personality, emotion and state, and persona instructions alone, the central behavior was the same in 62 of 64 pairs (C22, preprint). The amount of computation was not matched, and there are only 16 scenes. We treat a result in which G1 cannot win as possible from the start.
2. **Self-report is no substitute for behavior.** In people the correlation averages 0 to 0.20 across 5 domains such as self-control and empathy (A04; these are not Big Five values). In LLMs too, personality instructions move self-report greatly while their effect on behavior is small and unstable (C01). An observation of 80 models also finds no significant correspondence (C02).
3. **More information does not always improve prediction of choices.** In a study simulating 1,052 people in the United States, passing detailed self-reports did not improve prediction of incentivized economic choices (C15, version 4, before peer review).
4. **Scaffolding alone changes results.** In a study that added a state, there was an improvement of +32 to +67 points on 60 selected scenes, and compared with a control matched for length and cost, +15 to +32 points could be called the contribution of structure (25 to 90% depending on the pair). In another evaluation it was only −5 to +5 points (D06). That control passes content relevant to the question without structure and is close to T1 in the plan. There is no precedent of the same form for a sham state (S1); this plan adds it.
5. **Human personality moves only a little with events.** Across 7 large surveys and 196,000 people, b=0.05 on average (A14). A design in which personality changes greatly after a few dozen experiences cannot be called human-like growth.
6. **Reflection moves personality answers, but not necessarily in correspondence with events.** Of the combinations whose direction is known, 14 of 27 matched (C04).
7. **The grounds for a stamina gauge are weak.** The effect of willpower that is used up was d=0.04 across 23 laboratories (A26). We try the idea of explaining the choice to rest by the value of other things one wants to do (A24, theory).

## Research that already exists, and what we can add

| Study | What it already examined |
|---|---|
| HEART-Bench (C03) | Compared agreement of choices with no memory, memory only, persona only, and both. In the best model, persona only 73.0%, both 77.7% |
| PMM (C22) | Compared a baseline, persona instructions, and modules for personality, emotion and state |
| BFI-Adapt (C04) | Compared personality change after events, with a no-event control |
| JPAF (C23) | Bounded personality updates and reflection. No comparison with parts removed |
| Evolving Agents (C27) | Comparison with components for emotion, cognition and growth removed. 3 agents |
| PSYA (C29) | Reproduced group averages of psychology experiments with components for emotion, thought and behavior |

Within what we checked, we found no comparison that has both a group given the same information as text and a sham state matched for length. We may have missed some, so we do not write "the first".

## Results of checking the candidates named in the concept documents

| Candidate | Result |
|---|---|
| HEART-Bench (2605.30058) | A real preprint. 11 people, one answer per question. The license of the data is unconfirmed, so adoption is on hold |
| Do AI Personas Grow? (2608.06485) | A real preprint. We take its controls for events and rewording as a model |
| On the Behavioral Traits of LLM Agents (2609.32776) | A real preprint. A study of model quirks, not a comparison of personas |
| Generative Agents (2304.03442) | We refer to its retrieval formula and conditions for reflection. What it measured is "believability", not individual differences |
| genagents (2411.10109) | The current version has a different title and different results. State the version when citing |
| CoALA (2309.02427) | Peer reviewed (TMLR). Used to organize terms |
| Letta | The old server is retired. The current one is letta-code |

## What to read next

D13 (2508.08726, comparison of motivation components), B26 (change in attachment), B29 (replication of conformity), A02 (original on patterns per situation), B28 (trust), MemoryForge (2608.00007). We have found no evidence on whether personality shows in choices in Japanese, so a pilot in Japanese comes first.
