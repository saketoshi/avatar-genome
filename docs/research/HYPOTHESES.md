# Hypotheses (R0 draft)

2026-12-26. A draft before the pilot, not yet preregistered. Literature numbers correspond to the [literature map](literature_map.md).

## The question

With the same language model, compared with passing only persona text and memory, does making cognition, motivation and state explicit bring out differences in personality more clearly in the **choice of action**? Does change through experience correspond to the content of that experience?

Judging from prior work, "no difference" is quite possible. In the closest precedent, PMM (C22), adding modules for personality, emotion and state gave the same central behavior as persona instructions alone in 62 of 64 pairs. In people too, the correlation between self-report and behavior is low, averaging 0 to 0.20 across 5 domains such as self-control and empathy (A04; these are not Big Five values).

## Hypotheses to test (main experiment)

| ID | Hypothesis | Condition for support | Other explanations if it cannot be supported |
|---|---|---|---|
| H1 | A persona changes choices even when words expressing personality do not overlap with words in the options | B1's trait difference is greater than 0 | The persona does not reach the choice. The later comparisons lose their meaning, so the task is rebuilt |
| H2 | Computing and passing cognition, motivation and state widens the difference in trait-consistent choices | G1's trait difference is greater than **both** T1's and S1's | Passing the same information as text is enough, or there is just more scaffolding |
| H3 | The computed state makes switching of choices according to recent experience more correct | G1's state difference is greater than both T1's and S1's | Having it read the whole history is enough |
| H4 | Constrained reflection produces change that corresponds to events | The difference between branches with opposite experiences is greater in G2 than in both G2S and G2N. In addition, unrelated scenes and the branch with no events do not move | There is just more text, or it merely remembers the events |

Conclusions are one of three: "supported", "no meaningful difference" and "unclear". Non-significance is not taken as evidence of no difference. The conditions are detailed in section 8 of the protocol.

The symbols are explained in the [experiment protocol](EXPERIMENT_PROTOCOL.md).

## Competing explanations

| Explanation | Grounds | How to tell |
|---|---|---|
| There is just more scaffolding or context | On 60 selected scenes, structure contributed +15 to +32 points of an improvement of +32 to +67. In another evaluation, −5 to +5 points (D06) | The closest to D06's control is T1, which passes the same information as text. In addition there is S1, matched for length and number of calls and given the state of an unrelated history |
| It just knows more information | If only G1 knows the trait levels, that alone could let it win | T1, which passes the same information as text |
| It just makes up for memory retrieval misses | There is a case where reading the full text gives better recall of facts (D03) | Put the full history into T1 |
| It was just shown the persona many times | Faithfulness to the persona falls as conversation goes on (C11, C12) | Does not arise in trial A, which is a single move. Trial C compares re-presentation |
| It reproduces a lookup table written by the designer | D2A copies personality adjectives directly into need values (D08) | Judge only on scenes not in the table, made by someone who has not seen it |
| Exaggeration (caricature) | A case where adding persona information moved it away from reality (C14) | Do not decide superiority by the size of the difference alone. Report within-person variation and differences on unrelated scenes alongside |
| Quirks of a particular model | The sign of the weight of openness is opposite between models (C06). Behavior without a task differs greatly by model (D09) | Check the sign with a model of a different lineage |
| Only plausible narration changes | In human research too, frequency of comparison was related only to emotional stability on a questionnaire, not to an implicit measure. Behavior was not measured (A15) | Judge only by later choices, without showing the reflection text |

## Hypotheses to explore (not used for conclusions)

| ID | Hypothesis | How to compare |
|---|---|---|
| X1 | Rest is decided not by accumulating "fatigue" but by the value of other things one wants to do (A24. In A26 the effect of depletion is almost 0) | Fix the amount of work and change only how attractive the alternative activity is |
| X2 | Curiosity is not one property but a strategy per task (A22) | Correlations among 3 kinds of exploration task. If far above human values (.17 and .23 for the highest pair of tasks), it is too consistent |
| X3 | Associative links add nothing over search that retrieves similar items (by analogy with B08, which deals with human response speed) | Do memories that are not directly similar but linked in 2 steps affect choices? |
| X4 | Carry-over of mood adds nothing over the mean and the size of variation (by analogy with B23) | Give the same events with only the order changed |
| X5 | Most change goes back to the original over time | 3 points: just after, medium term, long term. Also include a condition with the record of change removed |
| X6 | Individual differences appear less in averages than in the pattern of "in this situation, do this" | Does an individual x scene term help predict unused scenes? |

## What we do not claim

- That it has emotions or consciousness.
- That it reproduces individual differences among people, because we use no data for comparison with people.
- That a larger difference is more human-like.
- That a comparison of this kind is the first in the world.
