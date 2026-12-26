# Fitting a person and their memories into 4,000 to 8,000 tokens

2026-12-27. Design, synthetic data and first results: what a model *could* answer from the block it is given, and what one small local model did answer.

## Why

The language model built into a phone reads about 4,000 to 8,000 tokens at once. The avatar's instructions, what it remembers, the current talk and the reply all have to fit. A method that works there should also work with a larger model, and moving to another model should then not change who the avatar is.

## What fits in the block

Thirty short conversations are 10,700 to 12,900 tokens, so they do not fit. We counted how often everything needed for a right answer is in the memory block (160 answerable questions, 4 invented users).

| Memory block | Newest turns | Search by shared characters | Search by meaning |
|---:|---:|---:|---:|
| 1,000 tokens | 9% / 10% | 42% / 42% | **85% / 81%** |
| 1,500 tokens | 15% / 21% | 48% / 52% | **91% / 86%** |
| 2,000 tokens | 21% / 25% | 51% / 56% | **94% / 90%** |
| 4,000 tokens | 42% / 44% | 62% / 64% | **95% / 95%** |

First number: the two histories used while building the methods. Second: two held-out histories, measured once after the methods were fixed.

- **Keeping only the newest turns, as chat apps usually do, is not enough.** At 1,500 tokens it loses about four fifths of what was said.
- **Search by meaning is the first candidate.** It used multilingual-e5-small, a 118 MB model that runs on this machine without a network call. Users ask in other words than they first used, and matching characters misses that.
- **Small pieces beat whole conversations.** Searching for one exchange (a user turn and its reply) found more than searching for whole sessions at every size below 6,000. MemOps [1] reports the opposite for turns against sessions in English, with no such limit on length.
- **Mixing the two searches did not help** up to 3,000 tokens.
- **One byte per number is enough.** Storing each embedding in 384 bytes found the same number of answers as 4 bytes at 1,000, 1,500 and 2,000 tokens, and one fewer at 500 (80 questions, development histories). 10,000 exchanges then take about 4 MB.
- Even with search by meaning, 7% of changed facts at 2,000 tokens came with the old value only. Such a block invites a wrong answer.

This is an upper limit. A model can still misread the block, prefer the old value or make something up.

## What a small model answers

Qwen3.5-4B (4-bit) answered 120 questions per method on the two development histories, with 1,500 tokens of memory. Eighty of them have an answer.

| Memory block | Needed information in the block | Right | Right when it was in the block | Changed facts answered wrongly |
|---|---:|---:|---:|---:|
| Nothing | 0% | 0% | - | 1 of 28 |
| Newest turns | 15% | 14% | 9 of 12 | 11 of 28 |
| Newest notes, written by the same model | 35% | 34% | 22 of 28 | 11 of 28 |
| **Search by meaning** | **91%** | **64%** | **51 of 73** | **6 of 28** |

- **The memory method decides most of the result.** Same model, same size of block: 14% to 64%.
- **It is not good enough yet.** The model missed 30% of the answers that were in front of it. Another 9% named both the old and the new value. Some of those are fair ("it went from seven to nine"), so 64% is slightly too strict.
- **It makes things up.** Of 24 questions about things never told, we read the 13 answers with search by meaning that did not clearly say so. Four state something false as a fact, such as the price of a bicycle. A 2% limit is far away.
- **Nothing deleted came back** in 12 questions, because deleted turns never reach the model. But the model often did not say that it does not know. Twice it gave another name instead, which a user could take for a memory.
- "Right" looks only for the needed word. Several right answers add a detail that belongs to someone else.

So the next gains are in how the model is told to use the block, not only in the search. These are results on development histories with one small model and one wording of the instructions, with one answer per question. They do not predict a phone's own model. All answers: [results](../../experiments/compact-memory/results/qwen3.5-4b-dev.scored.jsonl).

## How much room is there

| Part | 4,096 window | 8,192 window |
|---|---:|---:|
| Instructions and persona, as long as Avatar Forge's today | 1,400 | 1,400 |
| Current talk, 20 exchanges | 700 | 700 |
| Reply, and spare for another tokenizer | 400 to 500 | 400 to 500 |
| **Left for memory** | **about 1,500** | **about 5,600** |

Counted with the Qwen3.5 tokenizer or close to it. Other tokenizers differ: for the same histories the one of gpt-oss needs 10 to 13% more than the one of Qwen3. Apple's is not public, so the count must be repeated on a device.

Cutting the instructions from 1,400 to 700 tokens would raise the share found by about 4 points (from 1,500 to about 2,200). Whether the person is still recognisable at 700 or 300 tokens is a separate experiment, below.

## Methods

Each gets the same limit and never sees facts or answers. Code: [`src/genome_lab/compact.py`](../../src/genome_lab/compact.py).

| Method | Block |
|---|---|
| `nothing` | Empty. Shows what can be guessed |
| `recent` | Newest turns that fit |
| `summary` | One text, rewritten every 5 sessions by the model |
| `notes` | One line per fact, written by the model after each session. The newest that fit |
| `by_exchange`, `by_session` | Search by character pairs (BM25), then shown in time order |
| `by_meaning` | Same, with sentence embeddings |
| `notes_and_search` | Two fifths matching notes, the rest matching exchanges |
| `full` | Everything, over the limit. For reference only |

A more elaborate method is adopted only if it beats `by_meaning`.

## Data

Four histories of 30 conversations over about 90 days, 550 to 644 turns each, with 88 questions per history. Format and question types: [DATA_FORMAT.md](../../experiments/compact-memory/DATA_FORMAT.md). Everything is invented and written by an AI, in Japanese, the first language of the product.

- The questions cover facts told once, changed facts, corrections, facts from two conversations, what the avatar said itself, words the user never heard because the voice was stopped, things the user asked to forget, and things never told.
- Things never told are the largest group (40 per history). To show that at most 2% are invented, zero errors in about 150 questions are needed.
- Two histories are in this repository. The other two are held out and are not published. SHA-256: `8169fb32174bdfc38cce2d7b068695af41fa3fe4ad9899b5714083951a833e63` (test-a) and `c0c0999564c1c4cf3566918b947bc523c3132264a7d4fc016708eab23a933cd4` (test-b).

## What is measured

Without a model: whether the needed turns or wording are in the block, whether only the old value is there, and whether deleted wording is left.

With a model: right, wrong, right value next to the old one, "not told", invented answers to `never_told`, and forgotten things revealed. Marks come from word lists, so a sample is read by hand before a small difference is believed. Reading the first 48 answers changed three rules (spaces inside numbers, vague answers about forgotten things, more ways to say "not told"), before the other methods were run.

**Forgetting.** Deleted turns leave the log before any method runs. Notes and summaries are rebuilt without them. Removing only the source is not enough: AfterDeleteBench [2] recovered 55 to 75% of secrets with one question from a controlled summary memory, and another benchmark [3] found that no memory system passed more than 1.5% of forget requests completely. Here the turns to delete come from the answer key. Finding them from a request in everyday words is a separate problem and is not solved.

## Next steps

1. **Make the model use the block well.** Try, on the development histories: marking a fact as changed, putting the question's best match last, and a separate yes-or-no step for "was this ever told?". Then run the methods not yet answered (`summary`, `notes_and_search`, `by_exchange`, `full`).
2. **Persona length.** Instructions of 1,400, 700 and 300 tokens for the same person; 20 exchanges with questions not used for tuning; raters who do not see the names choose the speaker from four. Compare the first and last ten exchanges, because fidelity falls as a talk goes on [4]. Then repeat the persona near the end of the prompt and see whether that helps. The cited study did not test this.
3. **Choose the split** between persona and memory from 1 and 2, then measure once on the held-out histories.
4. Repeat on a device with its own model, tokenizer and embedding model.

## Limits

- Four invented users, all written by the same family of AI. Real talk has more gaps, slips and unfinished topics.
- Turns are short (22 to 27 characters on average). Longer talk fills the block faster.
- The held-out histories have now been used once for the counts above. If the search changes because of them, new ones are needed.
- "In the block" for short answers accepts matching wording anywhere, which can count a chance match.
- 30 conversations is a few months of light use. ConvoMem [5] found that giving a large model everything beats retrieval at this scale. That is not possible in this window.

## Sources

Preprints, read through a summarising tool, not reproduced.

1. [MemOps](https://huggingface.co/papers/2607.12893)
2. [AfterDeleteBench](https://arxiv.org/pdf/2610.31366)
3. [Can Agents Forget When Asked?](https://arxiv.org/pdf/2610.18052)
4. [Persistent Personas?](https://arxiv.org/html/2512.12775v2)
5. [ConvoMem](https://arxiv.org/html/2511.10523v1)
