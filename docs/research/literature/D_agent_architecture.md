# D: LLM agent architecture, memory, reflection, spontaneous behavior and open-source software

Written 2026-12-26.

**Limits of this version (read first)**
- Only 10 papers, D01 to D10, could be opened. Partway through, the shared WebFetch limit (100 per hour) was reached and the rest could not be opened. The target of 15 to 22 was not reached.
- D11 onward are **unconfirmed**. We only confirmed that the title appeared in search results or that the name was given in the request. Neither results nor numbers are written. Do not cite them as grounds.
- "Body" means that about the first 100,000 characters of the PDF were read through extraction by a small model. The end was not read. "Abstract only" is the arXiv abstract page. Check against the tables in the original before citing.
- Among the candidates for close prior research, D13 has not been read. **We do not claim novelty**.

## A. Papers opened and checked

### [D01] Park et al. (2023) Generative Agents: Interactive Simulacra of Human Behavior
- Venue and status: arXiv 2304.03442 (whether it was published at a conference was not confirmed in this extraction)
- URL: https://arxiv.org/pdf/2304.03442
- Checked: body (about the last 20,000 characters not read)
- Main results:
  - The retrieval score is the sum of recency, importance and relevance, each normalized to [0,1], with all weights 1. The decay of recency is 0.995 (per in-game hour), importance is scored 1 to 10 by the LLM, and relevance is the cosine similarity of embeddings.
  - Reflection starts when the total importance of recent events exceeds 150 (about 2 to 3 times a day). It makes 3 questions from the latest 100 records.
  - 100 raters. TrueSkill μ was 29.89 for the full version, 26.88 without reflection, 25.64 without reflection and planning, 22.95 for crowdworkers and 21.21 without memory, planning and reflection. The difference between the last condition and the full version is d=8.16.
- Limits and contrary evidence: what was measured is people's rating of "believability", not individual differences in choice of action. Conditions remove things in sequence, so the effect of memory alone and interactions are unknown. Retrieval failures, embellishment of memories and excessive cooperation are reported. There is no condition for motivation or emotion modules.
- Implication for this plan: usable for B2's retrieval and as defaults for starting reflection in G2, but "more believable" must not be taken as evidence that "individual differences appeared".

### [D02] Sumers, Yao, Narasimhan, Griffiths (2023/2024) Cognitive Architectures for Language Agents (CoALA)
- Venue and status: TMLR (v3 is camera-ready), peer reviewed
- URL: https://arxiv.org/abs/2309.02427
- Checked: abstract only
- Main results: a framework that organizes agents by memory modules, internal and external action spaces and decision procedures. No experimental numbers.
- Limits and contrary evidence: an organizing framework, not evidence that adding modules changes behavior.
- Implication for this plan: use it as shared vocabulary to write the differences between groups as "which memory is read and which internal actions were added".

### [D03] Pollertlam, Kornsuwannawit (2026) Beyond the Context Window: A Cost-Performance Analysis of Fact-Based Memory vs. Long-Context LLMs for Persistent Agents
- Venue and status: arXiv 2603.04814, preprint
- URL: https://arxiv.org/abs/2603.04814
- Checked: abstract only
- Main results: for recall of facts, putting in the full text (GPT-5-mini) scores higher than Mem0-style memory on LongMemEval and LoCoMo. On PersonaMemv2 the memory style is also competitive. With a context of 100,000 tokens, the memory style becomes cheaper after about 10 turns.
- Limits and contrary evidence: exact accuracy values are not in the abstract and are unconfirmed. The measurement is question answering, not choice of action.
- Implication for this plan: B2 needs a control that "puts in the full history". Without it, the effect of G1 cannot be told apart from B2's retrieval misses.

### [D04] Zhou, Han (2025) A Simple Yet Strong Baseline for Long-Term Conversational Memory of LLM Agents
- Venue and status: arXiv 2511.17208 v2, preprint
- URL: https://arxiv.org/abs/2511.17208
- Checked: abstract only
- Main results: splits conversation into self-contained sentences with their source turns, and looks them up with dense retrieval and filtering by an LLM. On LoCoMo and LongMemEval_S it equals or beats strong baselines with a much shorter context. The abstract has no numbers.
- Limits and contrary evidence: graph propagation is an optional addition, and what it adds by itself is unknown from the abstract.
- Implication for this plan: event units with source turns can be used as a record form for verifying "change grounded in events" in G2.

### [D05] Fu et al. (2026) Can LLM Agents Organize Their Own Memory? (SoMem)
- Venue and status: arXiv 2611.11929, preprint (2026-11-10)
- URL: https://arxiv.org/abs/2611.11929
- Checked: abstract only
- Main results: the agent organizes memory itself into linked documents, and summaries can be traced back to the original exchange. The differences from the strongest baseline are LoCoMo +2.66, BEAM-100K +3.10 and LongMemEval-S +2.00 (percentage points).
- Limits and contrary evidence: the differences are small, 2 to 3 points. Significance and comparison with the full text are unconfirmed from the abstract.
- Implication for this plan: the difference gained by refining memory may be small, so B2 may be fixed in a simple form.

### [D06] Fan et al. (2026) Can Agent Memory Systems Track Evolving State? (StateMemBench / StateMem)
- Venue and status: arXiv 2608.19652, preprint (2026-08-21)
- URL: https://arxiv.org/abs/2608.19652
- Checked: abstract only
- Main results: in 234 multi-session scenes, existing memory, retrieval and full text all have trouble answering "the current state". StateMem goes 0.205→0.363 against the strongest baseline (DeepSeek-V4-Flash) and 0.149→0.233 against the strongest memory system (Qwen-3.5-9B). Placed on top of 6 bases on 60 selected scenes, it adds +32 to +67 points. In a control matched for length and cost, +15 to +32 points of that are the contribution of the state structure. This control extracts content relevant to the question without structure. Computed from the 12 pairs in the table, the contribution of structure is 25 to 90% of the improvement and differs greatly by model.
- Limits and contrary evidence: "state" here is facts, constraints and decisions, not mood or motivation. It beats the full text on the same base in this evaluation (0.363 against 0.149, 0.233 against 0.149), but in recall-type evaluations (LongMemEval, LoCoMo) it is only "competitive". On LongMemEval with DeepSeek the contribution of structure is −5 to +5 points. Absolute values are low even after improvement.
- Implication for this plan: **a gain in G1 can arise just from "more context". A control (T1) is needed that is matched for length and passes the same information as text.** A control that passes an unrelated state (S1) differs from this paper's control and is something the plan adds.

### [D07] Xiong et al. (2025) How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior
- Venue and status: arXiv 2505.16067 v2, preprint (no venue stated)
- URL: https://arxiv.org/abs/2505.16067
- Checked: abstract only (no numbers)
- Main results: when a task resembles a retrieved memory, the output also resembles that memory. Wrong experiences accumulate and lower later performance, and experiences that look right can also do harm.
- Limits and contrary evidence: findings on task performance; generalization to consistency of personality is not verified.
- Implication for this plan: a "consistent personality" in B2 can arise just from imitating past behavior, so measure individual differences in new scenes that do not resemble memories.

### [D08] Wang et al. (2025) Simulating Human-Like Daily Activities with Desire-Driven Autonomy (D2A)
- Venue and status: ICLR 2025, peer reviewed
- URL: https://arxiv.org/pdf/2412.06435
- Checked: body (about the last 20,000 characters not read)
- Main results:
  - Chooses activities itself from 11 dimensions of desire indoors (hunger, social connection and so on). The base is LLaMA3.1-70B.
  - Win rates in pairwise comparison by GPT-4o were, indoors, 0.85 against ReAct, 0.72 against LLMob and 0.66 against BabyAGI. Outdoors, 1.0, 0.71 and 0.65.
  - Agreement between judge and people was 100% for pairs with high human agreement, 80% for medium and 66.7% for hard pairs.
  - Ablation: removing the verbal description of desire values slows satisfaction. A planning width of 5 is better than 1. Adding Concordia's multi-step planning makes it slightly worse.
- Limits and contrary evidence: personality copies adjectives such as "extremely sociable" directly into expected values and decay rates of desires (2.0/1.5/1.0/0.5 per hour), so individual differences are put in by the designers. In the part extracted, no conditions comparing persona only, memory, motivation and reflection step by step were found. Decay is linear and the dimensions are rules of thumb (limits stated by the authors themselves).
- Implication for this plan: the first candidate for G1's motivation component, but so that it does not just reconfirm differences embedded by the mapping, comparison with B1/B2 that have the same trait text and a control with the mapping swapped are needed.

### [D09] Szeider (2025) What Do LLM Agents Do When Left Alone? Evidence of Spontaneous Meta-Cognitive Patterns
- Venue and status: arXiv 2509.21224, preprint
- URL: https://arxiv.org/abs/2509.21224
- Checked: abstract only
- Main results: 18 continuous runs without a task, over 6 models. They split into 3 patterns, multi-cycle production, inquiry into its own cognitive processes, and conceptualizing its own nature, and the tendency differed strongly by model. Some models took the same pattern every time.
- Limits and contrary evidence: only 18 runs. Not a comparison with people of different personalities set up.
- Implication for this plan: **spontaneous behavior may be dominated by quirks of the base model.** Always measure B0 without a task, and if possible look for reproduction in 2 or more base models.

### [D10] Huang et al. (2024) Large Language Models Cannot Self-Correct Reasoning Yet
- Venue and status: ICLR 2024, peer reviewed
- URL: https://arxiv.org/abs/2310.01798
- Checked: abstract only (accuracy numbers unconfirmed)
- Main results: self-correction without outside cues cannot fix reasoning errors, and results sometimes get worse after correction.
- Limits and contrary evidence: about reasoning tasks with right answers; it does not apply directly to updating personality, which has none.
- Implication for this plan: always feed recorded events and outcomes into G2's reflection, and include "reflection without events" as a control.

## B. Candidates for the closest prior research

In the first survey only titles were known. D13 has still not been read.

### [D11] Authors unconfirmed (2026) Towards Human-Like Interaction: A Structured Psychological Computation Framework for Persistent Personality, Dynamic Affect, and Experiential Learning
- The body was checked after this. For the content see C22 in [C_llm_personality.md](C_llm_personality.md).

### [D12] Authors unconfirmed (2026) Structured Personality Control and Adaptation for LLM Agents
- The body was checked after this. For the content see C23 in [C_llm_personality.md](C_llm_personality.md).

### [D13] Authors unconfirmed (2025) Simulating Generative Social Agents via Theory-Informed Workflow Design
- Venue and status: arXiv 2508.08726, peer review status unconfirmed · URL: https://arxiv.org/html/2508.08726v1 · Checked: unconfirmed
- Main results: unconfirmed · Limits: unconfirmed
- Implication for this plan: it came first in a search for ablations of motivation, so check whether it has a condition for a motivation module.

### [D14] Authors unconfirmed (2026) HEART-Bench: Do LLMs Make Persona-Consistent Decisions?
- The body was checked after this. For the content see C03 in [C_llm_personality.md](C_llm_personality.md).

### [D15] Authors unconfirmed (2025) Simulating Human Behavior with the Psychological-mechanism Agent: Integrating Feeling, Thought, and Action
- The body was checked after this. For the content see C29 in [C_llm_personality.md](C_llm_personality.md).

## C. Other unconfirmed literature

All **unconfirmed** (neither body nor abstract opened).

| ID | Title | URL | Why read it |
|---|---|---|---|
| D16 | MicroVerse: An Instrument for Measuring Self-Authored Identity Drift in Long-Horizon Multi-Agent Language-Model Simulations | https://arxiv.org/pdf/2608.15844 | How to measure drift of a self-image written by the agent itself (G2) |
| D17 | Sentipolis: Emotion-Aware Agents for Social Simulations | https://arxiv.org/html/2601.18027 | Effect of an emotion module (G1) |
| D18 (checked in C28) | PsychoAgent: An Affect-Sensitive Cognitive Architecture for Conflict-Aware Memory in LLM Agents | https://arxiv.org/pdf/2608.07438 | Coupling of emotion and memory (G1) |
| D19 (checked in C27) | Evolving Agents: Interactive Simulation of Dynamic and Diverse Human Personalities | https://arxiv.org/pdf/2404.02718 | Precedent for personality change (G2) |
| D20 | Emergi-PersonaOS: A Persona Agent Operating System for Situational Adaptation and Controllable Evolution | https://arxiv.org/pdf/2609.27417 | Controlled change (G2) |
| D21 | Personality-Driven Decision-Making in LLM-Based Autonomous Agents | https://arxiv.org/pdf/2504.00727 | Whether B1 alone changes choices |
| D22 | RAG vs. GraphRAG: A Systematic Evaluation and Key Insights | https://arxiv.org/abs/2502.11371 | Comparison of graph memory and ordinary retrieval |
| D23 | Proactive Conversational Agents with Inner Thoughts | https://arxiv.org/abs/2501.00383v2 | Spontaneous utterances |
| D24 | We audited LoCoMo: 6.4% of the answer key is wrong and the judge accepts up to 63% of intentionally… (blog; the numbers are the wording of the title and were not verified) | https://penfieldlabs.substack.com/p/we-audited-locomo-64-of-the-answer | Criticism of LoCoMo |
| D25 | ConvoMem Benchmark: Why Your First 150 Conversations Don't Need RAG | https://arxiv.org/html/2511.10523v1 | Full text for short histories |
| D26 | Honest Lying: Understanding Memory Confabulation in Reflexive Agents | https://icml.cc/virtual/2026/78008 | Confabulation through reflection (harm in G2) |

Known literature that we tried to fetch and could not open: Humanoid Agents (2310.05418), Reflexion (2303.11366), HippoRAG 2 (2502.14802), LongMemEval (2410.10813), Sleep-time Compute (2504.13171). The original LoCoMo paper was not tried.
The sections on associative and graph memory and on sleep-time compute are **blank**, because no primary source was opened. From this document we cannot say whether the graph style wins or loses against ordinary retrieval.

## Open-source software

Checked on each GitHub page (saved copies fetched 2026-09-30 to 12-18). The dates of the last commit and release mostly do not appear on the page, and release lists and PyPI could not be opened because of the limit, so they are **unconfirmed**. "Decision" is the author's judgment, and the code has not been run.

| Item | License | Last release and activity | What can be reused | Decision and reason |
|---|---|---|---|---|
| joonspk-research/generative_agents | Apache-2.0 (terms for image assets not stated) | No release shown, 31 commits. Date unconfirmed | Implementation of retrieval and reflection, the Smallville environment | **Comparison only**. An old structure verified on Python 3.9.12, and costly. Reimplement only the formulas and thresholds |
| StanfordHCI/genagents | MIT | No release shown, 13 commits. Date unconfirmed | Implementation of agent memory and responses | **Comparison only**. The data on more than 1,000 people, based on interviews with real people, is not public and does not fit the policy of using only fictional people. The public part derived from the GSS is not used either, because it comes from a real survey |
| letta-ai/letta | Apache-2.0 | The old V1 server is retired to the `archive` branch; the current one is letta-code. Date unconfirmed | The idea of memory blocks | **Not adopted**. Avoid depending on the old version |
| letta-ai/letta-code | Apache-2.0 | Date unconfirmed | Memory tracked with git (MemFS), `/sleeptime`, scheduled starts | **Comparison only**. It rewrites its own context, so control of conditions between groups breaks down. Borrow the idea of keeping differences in git |
| letta-ai/sleep-time-compute | MIT | 4 commits. Date unconfirmed | Experiment scripts for GSM/AIME | **Not adopted**. For reproducing math tasks, not a component for personality research |
| a16z-infra/ai-town | MIT | No release shown, 1,147 commits. Date unconfirmed | A town with a screen (Convex, PixiJS) | **Not adopted (R0)**. Many elements are for display. A candidate for a later demo |
| camel-ai/oasis | Apache-2.0 | Notice of a dependency update on 2026-08-19. Version unconfirmed | Social media environment, 23 kinds of action, up to 1 million agents | **Comparison only**. Made for group scale and too large for testing mechanisms within an individual |
| google-deepmind/concordia | Apache-2.0 | Version and date unconfirmed | Attaching and removing components, separation of game master and people, simultaneous and asynchronous progress | **Candidate for adoption (first)**. B0 to G2 can be expressed by the presence of components. D08 also used Concordia's planning component in its comparison. Decide after a small trial, looking at cost and how easily records can be taken |
| microsoft/TinyTroupe | MIT | main is 0.9.0 (checked on 2026-12-26; no date stated) | JSON specification of people, cache of API responses, cost records, verification with t and KS tests | **Comparison only**. Refer to its specification format and caching. It states that the API changes often |
| mem0ai/mem0 | Apache-2.0 | Version and date unconfirmed | Append-only extraction, combined search by meaning, BM25 and proper names | **Comparison only**. It states that the published values (LoCoMo 92.5, LongMemEval 94.4) are from its own paid platform and that the OSS version will not give the same numbers. See D03 too |
| jakdot/pyactr | GPL-3.0 | Date unconfirmed | ACT-R's symbolic and subsymbolic processes | **Comparison only**. Because of the GPL it is not built into the main program, and the formulas needed are implemented ourselves from the literature |
| SoarGroup/Soar | BSD-2-Clause | Mentions 9.6.5; latest version unconfirmed | Cognitive architecture, connections to Python and others | **Not adopted (R0)**. Rules must be written by hand, and it falls outside a comparison of components with the same LLM |
| ACT-R itself (Lisp) | Unconfirmed | Unconfirmed | Unconfirmed | **On hold**. The official distribution site was not opened |

## Open questions

The predictions are the author's proposals. Numerical thresholds are settled in the preregistration after seeing the variation in the pilot.

1. **H1 an explicit state produces differences in behavior** against **H1' there is just more context** (D06, D08)
   - Prediction: if H1 is right, G1 shows larger differences in choice between people (relative to variation within a person) than a control given an unrelated state or another person's state, matched for length and cost. If the confidence interval of the difference includes 0, H1 is not supported.
2. **H2 individual differences are only a reproduction of the mapping embedded by the designer** (D08)
   - Prediction: if H2 is right, differences between people in G1 are almost explained by choices predicted from the mapping, and in scenes for which no mapping was written the difference falls to about B2's level. If G1 beats B2 in undescribed scenes too, H2 is rejected.
3. **H3 imitation of memory is enough for consistency of personality** (D07)
   - Prediction: if H3 is right, no difference between B2 and G1 appears either in scenes similar to the past or in new ones. If G1 is ahead only in new scenes, it is rejected.
4. **H4 the effect of memory is decided not by the retrieval method but by whether the information is there** (D03, D05)
   - Prediction: if H4 is right, the distribution of choices does not change between B2 with the full history and B2 with retrieval. If G1's advantage disappears with the full text, G1's effect was making up for retrieval misses.
5. **H5 reflection produces change grounded in events** against **H5' reflection drifts regardless of events** (D01, D10)
   - Prediction: if H5 is right, swapping events changes the direction of updates too, and reflection without events gives almost 0 updates. If it moves as much without events, or the direction does not correspond to events, it is rejected.
6. **H6 spontaneous behavior is decided not by the person but by quirks of the base model** (D09)
   - Prediction: if H6 is right, the kinds of behavior without a task are explained more by differences between models than by the persona. If in G1 the share explained by the person exceeds the share explained by the model, it is rejected.

### Proposed changes to the plan
- Add 3 control groups: (a) a sham state matched for length and cost, (b) B2 with the full history, (c) reflection without events or with events swapped.
- Make the main metric not a rating of "believability" but the difference between people and the within-person reproducibility of choices in the same scene.
- Do not freeze the composition of groups until D13 is read. Do not claim novelty.
