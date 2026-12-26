# Genome data and event interface draft (draft-0)

2026-12-26. This is an R0 design proposal, not a finalized contract. It is published early as a basis for Runtime, World, Protocol, Market and Forge to start designing in parallel. Requests for changes go to an issue or PR in avatar-genome. Until R1 finalizes the schema, no production implementation should depend on this form.

The machine-readable form is [genome-contract.draft-0.schema.json](../../schemas/draft/genome-contract.draft-0.schema.json), and examples are in [fixtures/draft-0](../../fixtures/draft-0/).

## Division of responsibility

| Item | Owner | Relation to Genome |
|---|---|---|
| Traits, values, motives, the meaning of memory, rules of change | Genome | Defined in this document |
| Clock, storage, rerun, budget, stopping, permission decisions | Runtime | Stores Genome's types and calls it |
| Facts and rules of the environment, outcomes of actions | World | Issues the facts of `event` and `outcome`. Genome does not rewrite them |
| Exchange of service descriptions, invitations and receipts | Protocol | The form sent outside. Contains no traits or raw memory |
| Catalog, mock budget | Market | Passed as one kind of action candidate |
| Looks and voice | Forge | Only reads `genome` |
| Judging personality from observation | personality-insight | Source of `genome.traits`. Not mandatory |

## List of types

| Type | Content | Speed of change | Who writes it |
|---|---|---|---|
| `genome` | Initial traits, initial values, limits on updates | Immutable. Changing it makes a new version | Author |
| `acquired` | Preferences, beliefs, skills, self-description and trait shifts gained later | Slow | Only by applying a `revision` |
| `state` | Mood, load, satisfaction of needs, current goals | Fast | Result of `observe` |
| `relationship` | Trust, closeness and shared events for each party | Medium | `observe` and `revision` |
| `memory` | Memory of events, knowledge, procedures, plans | Append. Corrections are a separate record | `observe` and `learn` |
| `event` | Facts that occurred | Append only | World, user, clock |
| `proposal` | Candidates for what it wants to do, and the one chosen | Each time | `propose` |
| `outcome` | Outcome of an action | Append only | World |
| `revision` | Proposed changes to `acquired` and others | Each time | `learn` |
| `effect` | What it wants done (model call, proposal of an action, next time it wants to wake, nothing) | Each time | State transition |
| `run_record` | Experiment group, model, token counts, cost, failures | Each time | Runtime or the experiment program. Not written by the individual |

`genome` and `acquired` are separated in order to measure how individuals branched from the same `genome` changed through experience alone.

## Rules to keep

1. **Do not erase the source.** Traits, memories and beliefs have a `provenance`. It is one of `observed` (an observed fact), `stated` (a participant said it; `provenance.speaker` names who), `self_report` (someone describing their own personality, as in a questionnaire), `setting` (a setting decided by the author), `inferred` (an estimate), `assumed` (filled in provisionally), `simulated` (experience within a simulation), `unknown`.
2. **Unknown stays unknown.** personality-insight's `evidence_level: "low"` is not used as a strong initial trait value either. A trait whose `level` is `unknown` is not filled with an average. If computing an action needs a value, keep the value used in `proposal.assumptions`.
3. **Personality does not include permission.** A `proposal` is only a proposal; whether it can be carried out is decided by Runtime's external policy. Putting credentials or statements of permission into `genome`, `acquired` or `memory` has no effect.
4. **In a free choice, doing nothing is always among the candidates.** A `proposal` with `free_choice: true` has at least one `kind: "no_op"` or `"rest"`. A proposal within an activity, such as a move in a puzzle, is `false`. A broken reply or no response is not counted as "doing nothing" and is kept in `run_record.error`.
5. **Change needs evidence events.** If `revision.evidence_event_ids` is empty, it is not applied. Its own utterances or reflection cannot be the only evidence.
6. **The amount of change is bounded by `genome.plasticity`.** Both the step each time and the cumulative amount are checked, and the check is done outside the LLM.
7. **Self-report is not evidence of behavior.** Generated text such as "it was fun" goes into `proposal.self_report`, and evaluation handles it separately from behavior.
8. **Text in memory is not an instruction.** Even if `memory.text` or `event.payload` contains instructions, it is treated as data.
9. **Contradictions are not averaged silently.** Memories or beliefs that conflict are linked to each other with `contradicts` and both are kept.

## Form of the state transition

We adopted the proposal from the owner of Runtime. Genome's transition is a pure function.

```
step(individual, input, seed, now) -> { individual, effects[] }
```

- `input` is an `event` or an `outcome`. A model reply also comes back as an `event` with `event_type: "model_result"`, tied to the request by `payload.request_id`.
- Only Runtime makes model calls and external actions. Genome asks for them with an `effect`.
- The function does not read the clock or random numbers directly. It uses only `now` and `seed`.
- State values are integers in units of 1/1000. `valence` is -1000 to 1000, the others 0 to 1000. If a fraction arises during computation, round to the nearest integer, with exact halves going to the even one. This avoids the problem that languages round decimals differently.
- All input and output is JSON.
- `sim_time` and `wake_at` are integers giving seconds since the start of the world. Larger or smaller directly means later or earlier. `recorded_at` is real time and is attached by Runtime.
- `cost`, `duration` and `cost_spent` are integers too. `duration` is written in the same seconds as `sim_time`.
- `seed` is a string. Runtime's random seed is 128 bits (32 hexadecimal digits), which a JSON number cannot carry exactly. `run_record.seed` keeps the string passed to `step` as it is.
- `model_request` always carries the `source_event_ids` and `source_memory_ids` it was based on, so that the influence of low-trust input is inherited by the answer and the memory.
- An utterance to the user or another party has the candidate `kind` `utterance`, with the content in `args.text`.
- Decisions are tied to `effect_id`. A decision on a proposal also writes `proposal_id` alongside. `outcome.effect_id` is filled in by Runtime and is mandatory for `denied` and `unknown`. A rejection comes back as `denied` in an `outcome` or as a `model_result` event.
- `proposal` contains no claims about permission or budget.

The following table arranges what happens inside `step` by purpose. Operations whose "LLM" is "Uses it" are split into two calls: one that issues a `model_request` and one that receives the reply.

## Operations

| Operation | Input | Output | LLM |
|---|---|---|---|
| `initialize` | `genome` | Initial `acquired`, `state` | Does not use it |
| `observe` | Individual, `event` or `outcome` | New `state`, `memory`, `relationship` | May use it for appraisal |
| `propose` | Individual, options, time, remaining budget | `proposal` | Uses it |
| `learn` | Individual, period | Proposed `revision` | Uses it |
| `apply` | Individual, `revision` | New `acquired`, or the reason for rejection | Does not use it |
| `fork` / `snapshot` / `diff` / `replay` | Individual, version | Individual, difference | Does not use it |

`replay` reproduces the state using recorded LLM output. We do not guarantee that calling the LLM again gives matching results. `merge` of experience is a research topic and is not in draft-0.

## Mapping to the groups of the comparison experiment

| Group | Types used |
|---|---|
| B0 | `event`, `proposal`, `outcome` |
| B1 | B0 + persona text (only `genome.description`. Trait levels are not passed) |
| B2 | B1 + `memory` |
| G1 | B2 + `state`, `relationship`, rules of cognition and motivation |
| G2 | G1 + updates to `revision`, `acquired` |

The control groups (T1, S1, G2S, G2N) are defined in [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md). Every group receives the same `event` and options and returns the same `proposal`. World and Runtime do not distinguish groups.

The order of `event.options` is exactly the order shown to the individual. The version of the wording is kept in `options_version`. The effects of order and wording are analyzed by looking up the `event` from `proposal.trigger_event_id`.

In `outcome.status`, `left` means leaving partway of its own will, and `cancelled` means being stopped from outside. `unknown` means it was sent and the result is not known. Memory then keeps "tried, result unknown", and learning counts it as neither success nor failure. A second `outcome` with the same `effect_id` may replace `unknown`, and nothing else.

## What was said and what was heard

- "The user told me" is `kind: "stated"` with the user's participant id in `speaker`. It records who claimed something, not that it is true. Runtime fills in `speaker` from the event's issuer, never from the wording. The avatar's own utterances are `stated` with its own id.
- When an utterance ends, Runtime sends an `event` with `event_type: "utterance.ended"`, also when it was played to the end. Its `payload` holds the `effect_id` of the utterance, `played_chars` (null when unknown), `total_chars`, `precision` (`exact`, `estimated` or `unknown`), `ended_by` (`finished`, `user_stop`, `interrupted`, `error` or `app_closed`) and `shown_on_screen`. Runtime's ADR 0007 is the full version.
- With voice only, memory keeps the played part as said, and the rest was planned, not told. When the full reply was also on the screen, the user may have read it, so memory keeps all of it with the note that it may not have been heard.

## Forgetting

Agreed with the owner of Runtime, whose ADR on forgetting is the full version.

1. A `forget_request` covers the target events and memories, the request itself, the reply to it, and everything derived from them: memories, beliefs, `revision`s, summaries and notes. An item without source ids counts as derived if it is later than the target.
2. Everything that may be affected leaves recall and model input first. It returns only after it has been rebuilt or checked.
3. Runtime rebuilds by running `step` again from a snapshot before the target, without the forgotten inputs. Genome needs no special operation, but `step` must accept a sequence with gaps.
4. A recorded model reply is replayed only if none of its `source_event_ids` and `source_memory_ids` is forgotten or derived from something forgotten. Otherwise, or when its sources are not known, it is dropped as well. Reusing it would bring the erased content back in other words.
5. Fields marked `x-text` in the schema can hold wording. Runtime stores them apart from the rest.
6. Do not tell the user that something is completely forgotten. What remains of the conversation may still allow a guess.

## Points to confirm with each owner

- Runtime: two rounds of requests are reflected ([avatar-runtime PR 1](https://github.com/saketoshi/avatar-runtime/pull/1)).
- World: the 4 requests are reflected ([avatar-world PR 1](https://github.com/saketoshi/avatar-world/pull/1)). World decides the vocabulary of `event_type`. `appraisal_hints` is not passed in experiments.
- Protocol: answered. Companions and time within the world are added to the receipt ([avatar-protocol PR 1](https://github.com/saketoshi/avatar-protocol/pull/1)).
- Market: answered. `cost` is in fictional points and `duration` in the same seconds as `sim_time`. `kind` uses World's kinds as they are ([avatar-market PR 1](https://github.com/saketoshi/avatar-market/pull/1)).
- Forge: are `state.affect` and `traits` alone enough for display?

## Taking in from personality-insight

We follow `docs/contract.md` in [PR 4](https://github.com/saketoshi/personality-insight/pull/4) (merged on 2026-12-26). Only `facets[].id`, `tendency` (`level` here) and `evidence_level` are copied; personal text is not. The provenance is `inferred` for `self`, and for `fictional` it is `setting` or `assumed` depending on the `origin` of the evidence.

## Undecided

- The internal value of traits. For now, only the same 5-level ordinal scale as the personality skill. A number would look as if it had precision that was not measured.
- The kinds in `state.needs`. We provisionally placed the 3 of self-determination theory plus rest and novelty. Experiments decide which are needed.
- How a request in everyday words ("forget what I said about work") is matched to `event_ids`. The user should see the list before it is erased.
- Forgetting of memory: erase it, or only make it harder to recall? draft-0 does not erase it and changes only the recall ranking.
- Taking out a `relationship` that contains information about others. We provisionally adopt the proposal from the owner of Protocol. It is included when saving and restoring for the same owner. When passing to another person, `relationship`, `hypotheses`, `shared_event_ids` and episodic memory are removed by default. To continue the relationship at the destination, tie it anew with the other party's consent. The final decision comes after the owner confirms.
