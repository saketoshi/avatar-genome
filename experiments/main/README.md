# Fictional data for the main experiment (draft)

96 fictional people (48 pairs) and 95 scenes for trial A (H1, H2). **No trial with a real model has been run yet.** Before trying it, selection with B0, which is shown only the scene, is needed.

```
python experiments/pilot/check.py experiments/main   # about 30 seconds
```

| File | Content |
|---|---|
| `personas.json`, `design.json` | 96 people in 48 pairs, and the table assigning traits. The 2 in a pair differ only in the target trait |
| `scenes.json`, `keys.json` | 95 scenes (24 each for openness, conscientiousness and extraversion, 23 for agreeableness) and keys. `duration` is in seconds |
| `events.json` | 10 kinds of event x 8 texts |
| `ratings.json` | Judgments by 2 raters (Claude Opus and Claude Sonnet) |

People and scenes were made by separate AIs that were not shown each other's work. Only keys on which the 2 raters, blind to the trait, agreed are used. People and scenes from the pilot are not included.

The data is in Japanese; see the note in the [top-level README](../../README.md).

## Scenes for confirmation

Besides these, there are 47 scenes for confirmation, split off at random from the same candidates. They are not in this repository, so that whoever makes G1's rules does not see them.

## What was checked

- The share of keys guessed from word overlap alone was 25.3% (chance is 25.1%, p=0.37). For extraversion alone it is 28.9% (p=0.019), so a little remains.
- The difference in input length between T1/S1 and G1 is at most 1.3% within the same trial (in characters).
- In 4 examples with differences planted in a mock model, the H2 verdict came out as planted.

## Weaknesses

- The kind of option alone (help, meet people and so on) guesses 70.0% of keys. For how this is handled, see section 2 of the [experiment protocol](../../docs/research/EXPERIMENT_PROTOCOL.md).
- Kinds were assigned by one person in charge per option, so there is no agreement rate. In 56 of the 95 scenes there are 2 or more options of the same kind. G1's computation of monotony cannot tell those options apart.
- The people are drawn strongly. Another rater guessed the target trait in all 48 pairs. If the trait difference is near the ceiling in every group, what G1 adds cannot be measured. This is checked with B1 in the pilot.
- The words avoided by rewording were chosen from overlap with the scenes. The leak value is not an independent check.
- Both the makers and the raters are Claude. A sample check by a person has not been done yet.
- The 2 kinds of history used for H3 in trial A and the branches for trial B do not exist yet.
