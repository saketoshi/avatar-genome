# Human components and how Genome treats them (R0 draft)

2026-12-26. For each component, this sets out what human research lets us say and what it does not. "Treatment" is a design proposal, not a claim that the mechanism is the same as the human brain or mind. Numbers correspond to the [literature map](literature_map.md). For rows marked "background knowledge", the original was not checked this time.

## By component

| Component | What it predicts | Competing ideas and contrary evidence | Data that would tell | How it changes | What cannot be said |
|---|---|---|---|---|---|
| Traits (Big Five) | The tendency of behavior averaged over many situations. The correlation between questionnaire and averaged state is .42 to .56 (A01) | The correlation with a single state is .18 to .37 (A01). Self-report and behavioral tasks correlate 0 to .20 across 5 domains such as self-control and empathy (A04) | Same person x many situations x repetition | Moves a little over years (A12, A14) | Naming a trait from one choice |
| Patterns per situation (if-then) | Differences appear only in situations with an incentive (A10) | Differences in means alone may be enough. The original, A02, is unconfirmed | Pairs of situations differing only in the presence of an incentive | Unconfirmed | That the pattern is stable for long |
| Values | Choices when the value is important and constraints are weak (A17). The relation is strong for stimulation and tradition (A16) | Of 19 values, 4 have clear behavioral characteristics (A18) | Importance x strength of constraints | Originals not collected | That every value shows in behavior |
| Need satisfaction (self-determination theory) | Well-being is higher when satisfied (A19) | Not direct evidence that it changes choice of action. The "frustration" scale seems to reflect the direction of the items (A20) | Manipulate satisfaction only and measure choices | Short term | That adding need variables makes it human-like |
| Curiosity, exploration | More likely to choose an unknown option with 6 chances left than with 1 left. No difference between 6 and 11 (A21) | Not consistent across tasks (A22). 2 common factors appeared only when the model was simplified (A23) | 3 or more kinds of exploration task and a retest | Moderately stable within a task after 1 month (A22) | Driving everything with a single curiosity value |
| Rest, boredom, play | The higher the value of other activities, the sooner the present work is stopped (A24, theory). Avoids monotonous options (A25) | The effect of willpower that is used up was almost 0 in 23 laboratories (A26) | Amount of work x appeal of the alternative | By recent experience | That a stamina gauge is the human mechanism |
| Attention, working memory | About 3 to 5 items can be handled at once (B01) | Debate over fixed slots or allocation of resources | Vary the number that can be referred to | Almost fixed | That the number corresponds to an LLM's token count |
| Forgetting, recall | What appeared recently and often is recalled more easily (B04) | The replication of the forgetting curve has 1 participant (B05) | Manipulate recency and frequency independently | Time and use | Using human forgetting rates as they are |
| Association | Related concepts become easier to recall (B07, unconfirmed) | Can be explained by direct matching with the cue (B08) | Manipulate direct similarity and 2-step relations separately | Added by experience | That a graph structure is necessary |
| Reconstruction of memory | Later information changes memory (B09) | The same data becomes 35% or 4% depending on the criterion (B10, B11) | Difference between the original record and the recalled version | At each recall | The rate of false memories |
| Memory for plans | Recalled when a cue comes into view (B13) | Declines with age for either kind of cue; a difference by kind is not confirmed (B14) | Presence of a cue | Until the plan is completed | That a design that always shows the plan is human-like |
| Judging one's own confidence | Confidence itself is stable (B15) | Indices of how good the judgment is are unstable on retest (B15) | Judgments split across days. 100 is a guide within one day; across days some indices are insufficient even with 400. The pilot decides the number needed | Unconfirmed | That individual differences can be measured in 1 day |
| Deliberation | Thinks longer when the stakes are high (B16, unconfirmed) | Anything can be explained by how costs are set (B17) | Fix cost values first and predict | By situation | That people think optimally |
| Emotion, mood | Unrelated negative emotion increases behavior such as drinking and smoking. d=0.29 (B24) | The effect on intention is not significant (B24). Fine-grained indices of movement add little over the mean and the size of variation (B23) | Events with matched means and only the order changed | Minutes to days | That the variable is emotion itself |
| Self-narrative | The quality of narration is related to mental health (B25) | Mainly correlations, not evidence that it changes behavior | Measure narration and later choices separately | Years | That good narration is evidence of growth |
| Attachment, trust, relationships | Trust is decided by ability, benevolence and integrity (B28, unconfirmed) | The original could not be checked this time | What to entrust to a competent but dishonest party | Per party | Everything. On hold until reread |
| Social influence | Conforms to the majority (B29, unconfirmed) | Individual differences can vanish in strong situations | Manipulate the strength of the situation | By situation | A number for the strength of conformity |
| Development, change by events | The effect of events is small, b=0.05 on average (A14, 7 panels, 196,000 people) | Frequency of comparison was related, weakly, only to change on questionnaires. The effect of reflection alone is not separated, and behavior was not measured (A15) | Opposite events, no events, no reflection | Traits are slow, goals and beliefs fast (A11, theory) | That it is human-like for personality to change after a few dozen events |

## Treatment in Genome

| Component | In the first G1? | Form | Reason |
|---|---|---|---|
| Traits | Yes | Mainly the 5 domains, in 5 levels. Unknown stays unknown | Weak grounds for saying the 30 facets could be manipulated separately (A06) |
| Values | Only 2 | Rank | Stimulation, where differences appear easily, and benevolence, where they do not |
| Needs | Yes | One variable per need. "Frustration" is not separated | A20 |
| Exploration | Yes | A bonus for unknown options according to the number of chances left | Variation from calling again only increases haphazard exploration |
| Rest, boredom | Yes | The value of other options, and recent monotony | Easier to refute than a gauge that goes down |
| Emotion | Average mood only | 2 values: pleasant-unpleasant and arousal | Carry-over comes after the exploratory X4 shows whether it adds anything |
| Memory | From B2 on | Append events with their source. Recall is recency x relevance | Do not rewrite the original record |
| Association graph | No | Compared in X3 | No evidence confirmed that it beats simple search |
| Relationships | No | Only the type is provided | Not enough literature checked |
| Forgetting | Does not erase | Only lowers the recall ranking | No grounds for setting a rate |
| Self-narrative | No | G2's reflection text is recorded but not evaluated | Separate narration from behavior |
| Change | G2 only | Mainly moves goals, preferences and beliefs. Traits up to 1 level | If traits move a lot, we regard it as drift |

## Dividing the layers

Three layers by speed of movement.

1. **Hardly moves**: traits and the limits on change. Placed in `genome`.
2. **Moves with experience**: preferences, beliefs, skills, self-description. Placed in `acquired`.
3. **Moves right away**: mood, need satisfaction, current goals. Placed in `state`.

The grounds are the distinction between "traits" and "characteristic adaptations" in CB5T (A11), which is a theory, not a verified mechanism. Seeing in trial B which of traits and preferences moved lets us check whether the division is useful.
