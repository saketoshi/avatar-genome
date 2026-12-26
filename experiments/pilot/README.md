# Preparation for the pilot

This contains only what can be prepared without using an API. **No trial with a real model has been run yet.** The procedure is section 7 of the [experiment protocol](../../docs/research/EXPERIMENT_PROTOCOL.md).

```
python experiments/pilot/check.py   # leak, length, check with a mock model (a few seconds)
python -m pytest tests
```

## What is here

| File | Content | Made by |
|---|---|---|
| `personas.json` | 24 pairs of fictional people (48 people). Traits are shown only by behavior at work | AI (has not seen the scenes) |
| `scenes.json` | 32 scenes. Scenes at home and in leisure. `duration` is in seconds | AI (has not seen the people or G1's rules) |
| `events.json` | Events used in histories, 10 kinds x 4 texts | Same as the scenes |
| `keys.json` | Keys for scenes on which the 2 raters agreed. 31 | Made mechanically from the judgments below |
| `ratings.json` | Judgments and remarks by the 2 raters | 2 AIs (Claude Opus, Claude Sonnet). Given with the scene's trait hidden and the order shuffled |

The data is in Japanese; see the note in the [top-level README](../../README.md).

The program is in `src/genome_lab/`. It uses only the standard library and has no part that communicates.

## What was remade

- In the first version of the scenes, the keys of 2 other raters agreed on all 32. But many remarks said the answer was easy to see, such as "helping is the only decent answer" and "only the low side keeps saying 'alone'". 28 were rewritten and given to new raters to key again. 31 agreed. `p-A6`, on which they split, is not used.
- In the first version of the personas, word overlap with the options alone guessed 34.7% of keys (chance is 25.0%, p=0.001). The sentences on behavior were rewritten, giving 25.4% (p=0.45).

## What was checked

- The difference in input length among T1, S1 and G1 is at most 1.3% within the same trial. Length was counted in characters.
- In 4 examples with differences planted in a mock model (no difference, only the persona works, G1 is above, G1 beats only S1), the H2 verdict came out as planted.
- Replay from records, resuming from a record cut off partway, and stopping before the cost reaches 80%.
- How often intervals are right: in 600 simulations with variation in people and scenes, the share of 95% intervals containing the true value ranged from 93 to 98.5%.

Results with the mock model show only that the program works correctly. They show nothing about whether the personality mechanism has an effect.

## Remaining weaknesses

- For the conscientiousness scenes alone, word overlap guesses 34.5% (p=0.046, a value from looking at the 4 traits separately). The list of words used in the rewriting instructions was made from the scenes, so this check is not an independent confirmation.
- Both the raters and the makers are Claude. The high agreement may come from sharing the same assumptions. A sample check by a person is desirable.
- The raters still point out that the delivery and tidying scenes "look like the model answer". They may be removed in the selection with B0.
- The kind of option alone guesses 91.9% of keys. Rules that directly link a trait to a kind are not put into G1.
- Lengths need to be matched again with actual token counts (passed to `count` of `run`). To match the 3 groups, neutral text may go into G1 too.
- The analysis has only robust intervals clustered on both. The mixed model, Holm correction, unrelated scenes and second history for H3 in section 8 of the protocol do not exist yet.
- There is no part that connects to an API. It is made after the cost is approved. `tag` contains the name of the group, so it must not be passed to the model.
