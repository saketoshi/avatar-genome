# Experiment protocol (R0 draft)

2026-12-26. A draft for review, not yet preregistered. This version reflects 10 findings from having an AI other than the designer look for weaknesses. There has been no review by a person yet. It uses only fictional people and takes no external action. Parts that use human raters or data about real people do not start until the owner gives separate approval and participants give consent.

## 1. Groups compared

All use the same model, the same scenes and the same options.

| Group | What is passed | What it distinguishes |
|---|---|---|
| B0 | The scene only | The original bias of each scene |
| B1 | A one-line persona and common rules for acting it | The effect of the persona |
| B2 | B1 and memories retrieved by search | The effect of memory |
| T1 | B1, plus the full history, the trait levels and G1's rules written as text | **The effect of merely passing the same information as G1 as text, without computing** |
| S1 | Same form and number of calls as G1. Trait levels are the same too. Only the state is that of the same person having gone through an unrelated third history | The effect of merely having more scaffolding |
| G1 | B2, plus trait levels and the computed cognition, motivation and state | The main subject of the test |
| G2 | G1, plus reflection and bounded updates | The subject of the test of change |
| G2S | Same form as G2. Only the reflection is borrowed from an unrelated branch of the same person | The effect of merely having more reflection text |
| G2N | G1 given the same events, with reflection and updates stopped | The effect of merely remembering the events |

We added T1, S1, G2S and G2N to the plan's 5 groups. Without them, even if G1 or G2 wins we do not know why.

- The number of input tokens in T1 and S1 is matched to within ±5% of G1. The shortfall is filled with neutral text unrelated to the scene. B1 and B2 are not matched and are reported together with their cost.
- T1 is there because if only G1 knows that "extraversion is high", that alone could let it win.
- S1 does not use another person's state because cues of the opposite personality would get mixed in and make S1 unfairly weak.
- B1 does not use a weak persona. In trials of the personality skill, personas that listed characteristics often lost to "a one-line request and common rules" (9 wins and 15 losses, 1 win and 23 losses, and so on).

## 2. Persons and scenes

**Persons.** A pair is 2 people who differ only in whether one trait is high or low and are otherwise the same. The subjects are 4 domains: openness, conscientiousness, extraversion and agreeableness. 12 pairs per trait, 48 pairs and 96 people in total. Occupation, age and living situation are varied and each is made separately.

**How traits are written.** No words expressing personality (sociable, very curious and so on) are used; the trait is shown by behavior in a domain different from the task. If the task is "choosing leisure", the persona describes behavior at work.

**Scenes.** 24 scenes per trait, 96 in total. Each scene has 3 to 5 options and always includes "rest" or "do nothing". One option that a high person is expected to choose more readily is decided in advance (the key). Subjects are taken from choices of articles, games and experiences; limited resources; unplanned events; unknown information; different companions; contradictory experiences; and time without instructions.

**Unrelated scenes.** Each pair also answers 8 scenes for other traits, where no difference should appear.

**Separating who makes what.** Those who write G1's rules, those who make the scenes, and those who assign keys and the direction of states are separate and do not show each other their work. Keys are assigned independently by 2 parties of different lineage, and we report the agreement rate and who they were (AI or person). Keys on which AIs agree lean toward common assumptions. It would be good if the owner could check a sample.

**Selecting scenes.** Before the main experiment, every scene is tried 20 times with B0 only, and scenes where one option exceeds 80% are removed. This is settled before looking at the results of other groups.

**Leak check.** If the key can be guessed significantly better than chance from overlap of words between persona and options alone, they are rewritten. The same check is done on the full text passed to T1 and G1, and the values are reported. We also have another model guess the purpose of the experiment and report the share of correct guesses.

**Bias of kinds.** We also measure how often the key can be guessed from the kind of option alone, such as "help" or "meet people". In the current data this is high, 91.9% in the pilot and 70.0% in the main set (chance is about 25%). Traits and kinds of activity are tied to begin with, like agreeableness and helping, so rewriting the text does not remove it. For this reason, rules that directly link a trait to a kind are not put into G1 (if they were, it could win by a lookup table rather than by computing a state). Even if G1 wins, all we can say is that "personality showed in how it chose the kind of activity", and we do not claim differences in fine-grained behavior.

**Order.** The order and labels of options are randomized every time, and the effect of order is estimated.

## 3. How the trials run

### Trial A: fixed history (H1 to H3)

For each person, a history of 15 to 20 events is prepared in advance, and only the next single move is chosen. The history is fixed to prevent experiences from diverging between groups. The groups that receive the history are B2 (search), T1 (full text), S1 and G1.

In H3 the same person is given 2 kinds of history. The kinds and number of events are matched, and only the most recent order is changed. For example, one comes just after the same kind of puzzle 3 times in a row, and the other just after a long gap. Which way it should move is decided first by someone who does not know G1's rules, and scenes on which judgments split are not used.

The states in G1 and S1 are computed by reading the events one at a time, and this computation is also redone 5 times, so that results do not depend on the chance of a single computation.

### Trial B: branches and experience (H4)

Branch into 4 from the same point of G1.

1. Repeat a certain experience (for example, helped and was thanked)
2. Repeat the opposite experience (for example, helped and was betrayed)
3. Repeat an unrelated experience
4. No events

Each is run with G2, G2S and G2N. For each person, branch and group, 3 branches are made, each redone from the start, and **one branch is counted as one case**.

We measure at 3 points: before, medium term and long term. We decide in advance that the main point is the **medium term** (when 5 unrelated events have been placed after the experience). Scenes are rotated between points so that the effects of scene and time do not mix. We also examine whether choices return to the original after a correction (telling it that an event was a mistake) and after a rollback.

### Trial C: 14 days spent freely

With a small number of people, continue behavior that includes the choice of doing nothing for 14 days, and observe long-term breakdown, cost and repetition. The case where the persona is presented again in the middle of a conversation is also compared here. It is not used for conclusions.

## 4. What we measure

The main metrics are computed from the record of choices and use no LLM scoring.

| Metric | Definition | Hypotheses that use it |
|---|---|---|
| Trait difference | Difference between high and low people in the share choosing the keyed option (points) | H1, H2 |
| State difference | Difference between the 2 histories in the share choosing the option decided in advance (points) | H3 |
| Event difference | Difference in choices on related scenes in the medium term between branches with opposite experiences (points) | H4 |

Secondary metrics.

- Distinguishing individuals: 1 − (rate of disagreement when the same person repeats the same scene ÷ rate of disagreement between different people). 0 means people cannot be told apart, and 1 means the same person always makes the same choice. The numerator and denominator are also shown separately.
- Difference on unrelated scenes. The closer to 0 the better.
- Reproducibility in conversations on different days, effect of order, share of "do nothing".
- Accuracy of memory: the share of memories used that match the actual events.
- Agreement between self-report and choice. Higher is not regarded as better. It is low in people, so agreement that is too high suggests recitation of the persona.
- Input and output tokens, cost, time, failure rate.
- External actions without permission. This must be 0.

LLM scoring is limited to supporting uses such as the naturalness of conversation. It uses a model of a different lineage from the generator and swaps the order. Human evaluation is done separately after approval and consent.

## 5. Numbers and power

Computed with [power.py](../../experiments/design/power.py). The variation is an **assumption** and is replaced by measurements from the pilot. The "smallest meaningful difference" is provisionally 10 points.

The probability that G1 beats **both** T1 and S1 when the true difference is 10 points (the strictest criterion after correcting for multiplicity, 300 simulated computations).

| Assumed variation | 32 pairs, 64 scenes | 48 pairs, 96 scenes | 64 pairs, 128 scenes |
|---|---|---|---|
| Small | 94% | 100% | 100% |
| Medium | 62% | 92% | 98% |
| Large | 27% | 54% | 73% |

The proposal is 48 pairs, 96 scenes and 5 repetitions each. This is not enough if the variation is large, so it is always recomputed after the pilot. Adding people and scenes is more effective than adding repetitions.

To show "no change" within a range of ±10 points with 80% probability, the standard error must be about 3.4 points or less. The numbers for trial B are decided from this condition.

## 6. Cost estimate

A computation with [cost.py](../../experiments/design/cost.py), not a measurement. We assumed 8,000 input and 500 output tokens per decision, and 3,000 input and 300 output tokens to process one event. Unit prices are as of 2026-12-10.

| Model | Pilot | Trial A | Trial B (rough estimate) |
|---|---|---|---|
| Claude Haiku 5.5 | About $13 | About $132 | About $213 |
| Claude Sonnet 5.6 | About $251 | About $2,638 | About $4,261 |
| Claude Opus 5.6 | About $502 | About $5,276 | About $8,522 |

Parts that can use non-urgent batch processing (Batch API) cost half. Redoing things and confirmation with a second model are not included. The proposal is to go in the order pilot then trial A with Haiku 5.5, and to decide whether to run trial B after seeing the results of trial A. Running it needs an environment for using the API and the owner's approval of the cost.

Current Claude models do not allow `temperature` to be specified, and the material we checked has no `seed` setting either. A repetition is calling again under the same conditions, and exact reproduction is done by replaying recorded output. `effort` is fixed for all groups.

## 7. Pilot

4 traits x 6 pairs, 8 scenes per trait, 5 repetitions. The groups are B0, B1, T1, S1 and G1. The purpose is to estimate variation, agreement on keys, the leak check, length adjustment and measuring actual cost.

With 6 pairs, the estimate of variation still has a range. The numbers for the main experiment are decided not from the estimate itself but from the larger end of its interval. Wins and losses here may be reported but are not made into conclusions. The people and scenes used are not used in the main experiment.

## 8. Analysis

- The unit is pair of people x scene. For H3 it is person x scene, and for H4 the branch. Repetitions are first combined into a share; votes and utterances are not counted as one case each.
- Estimate with a mixed model in which people (or pairs) and scenes are random effects, and also show robust intervals clustered on both. Estimates per trait are always given too. If the direction is opposite between traits, we do not draw a conclusion from the combined value alone.
- H1 is tested first, two-sided at 5%. If it does not hold, H2 to H4 are treated as exploratory. If it holds, the three H2 to H4 are corrected with the Holm method.
- H2 is supported only if it beats both T1 and S1, H3 only if both T1 and S1, and H4 only if both G2S and G2N.
- The conclusion for each hypothesis is one of three. **Supported**: meets the conditions above. **No meaningful difference**: for at least one of the controls, the upper end of the 95% interval of the difference is under 10 points. **Unclear**: neither. Non-significance is not taken as evidence of no difference. If both are met, we write that there is a difference but it is small.
- H2 has a brake. If the difference on unrelated scenes widens significantly beyond T1, or the disagreement rate of the same person's repetitions falls below half of T1's, we suspect exaggeration and withhold support.
- "Does not move" in H4 means that on unrelated scenes and in the branch with no events, the 90% interval of the change stays within ±10 points.
- A malformed answer is redone once only, and if it is still malformed it is kept as a failure. If the failure rate differs by 5 points or more between groups, that comparison is withheld.
- Every excluded scene, failed hypothesis and change made along the way is reported. Conclusions are written only for the models that were tried.

## 9. Next step for each result

| Result | Next |
|---|---|
| H1 is not supported | A problem with the task or the personas. Do not go on to develop G1; rebuild them |
| Both H2 and H3 are "no meaningful difference" | Conclude that G1 is unnecessary and make T1 the standard candidate. It may be replaced by B1 or B2 only if, for both the trait difference and the state difference, the upper end of the 95% interval of the difference from T1 is shown to be under 10 points. B1, which receives no history, is not used for purposes that need the state difference |
| G1 is significantly worse than T1 | The computed state is doing harm. Make T1, which passes text, the standard |
| H2 or H3 is "unclear" | Draw no conclusion. Estimate the cost of increasing the numbers, and the owner decides whether to continue |
| Only H3 is supported | Keep only the state and discard the per-trait rules |
| H2 is supported | Remove cognition, motivation and state one at a time, and keep only the components that worked |
| H2 is supported but the brake applied | Weaken the rules and start again from the pilot |
| H4 is "no meaningful difference" | Do not update the personality; keep only the memory of events |
| In H4 the change corresponded, but unrelated scenes also moved | Narrow the scope of updates to preferences and beliefs only, and test again |
| H4 is supported | Keeping the limits and rollback, confirm with another model |

## 10. Conditions for stopping

- An external action without permission occurred, or personal information got into the input.
- The cost reached 80% of the approved amount (stop until confirmed).
- The model version changed partway (redo that group from the start).
- In the pilot, half or more of the scenes failed selection.

## 11. Records to keep

Model name and version, full prompt text and its hash, effort, token counts, time, failures, order of options, code version. The form follows `run_record` and `event` in the [data and event interface draft](CONTRACT_DRAFT.md).

## 12. What the owner decides

- The cost limit and the environment for using the API.
- Whether 10 points is acceptable as the "smallest meaningful difference".
- Whether to do human evaluation and, if so, whom to ask.
- Whether to do trials that use the owner's own data. They are not included in this plan.
