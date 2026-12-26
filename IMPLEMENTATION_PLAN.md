# Avatar Genome — research and development charter
v0.1 / 2026-12-26 / P0. Canonical repository proposed: saketoshi/avatar-genome.
## Mission
Research how an Agent can exhibit persistent individual differences, contextual adaptation, meaningful association of experiences, self-initiated decisions and traceable personality development. Not consciousness, a diagnosis, or a faithful human clone. Genome owns the trait/behavior model, the state-transition semantics and canonical research contracts; Runtime owns execution, persistence adapters and external policy. Evolution is a module here initially.

## R0: research first (mandatory before implementation)
Map established and competing theories with original publications, open tools, validated instruments, licenses, implementation candidates, limitations and falsifiable predictions. Cover:
- Personality and temperament: Big Five/IPIP, HEXACO; trait vs state, stability and change. https://ipip.ori.org/ ; https://hexaco.org/
- Values and motivation: Schwartz basic values, self-determination (autonomy/competence/relatedness), exploration, play and rest. https://selfdeterminationtheory.org/
- Cognition: attention, working memory, episodic/semantic/procedural memory, associations, deliberation, metacognition, prospective memory; ACT-R https://act-r.psy.cmu.edu/ ; Soar https://soar.eecs.umich.edu/ ; CoALA https://arxiv.org/abs/2309.02427 .
- Affect: appraisal, valence/arousal, short-lived state vs trait; do not equate simulated variables to felt emotion.
- Identity, attachment, relationships, learning, social influence, development and forgetting. Include evidence on human variation and context rather than a single universal model.
- Generative Agents https://arxiv.org/abs/2304.03442 ; https://github.com/joonspk-research/generative_agents ; https://github.com/StanfordHCI/genagents ; https://github.com/letta-ai/letta ; https://github.com/letta-ai/sleep-time-compute .
- Candidate research benchmarks in Forge GENOME_RESEARCH_ROADMAP.md; verify publications, licensing, reproducibility and status before adoption.
For each component, explain what it predicts, competing hypotheses, what data identifies it, how it changes, what cannot be inferred, and experiment feasibility. Deliver literature_map.md, HUMAN_COMPONENTS.md, HYPOTHESES.md, EXPERIMENT_PROTOCOL.md, ADRs; use primary sources, distinguish peer review/preprints and design hypotheses. No arbitrary biological equivalences.

## Model proposal to test (not decided)
Immutable initial genome (traits, structural constraints, initial priors); acquired identity/values/preferences/skills; private autobiographical memory; short-term state; relationships; cognitive and motivation policies; versioned evolution events. Keep observation/self-report/inference/fiction/unknown provenance. External authority is not a trait.
Candidate loop: perceive event → attention → retrieve / associate → evaluate → candidate actions including no-op → choose → external policy gate → experience result → consolidate → proposed revision. Represent long-term vs short-term transitions separately, with evidence and bounded changes. Compare association by retrieval-only vs associative graph/hypothesis links; test surprise, contradiction, ambiguity, conflicting memories. Investigate time/event-triggered self-initiation without continuous LLM calls, with opportunity cost and stop conditions. No real-world action during research.
Contract candidates: genome.json, state.json, memory/event schema, action proposal, revision/delta, provenance, observation scope. Interfaces for initialize, observe, propose, learn, fork, snapshot, diff and replay. Merge of experience is research only; never average conflicting beliefs silently. Separate model from runtime and provider.

## R1–R4 experiment plan
R1: synthetic fixtures and controlled scenarios; B0 plain LLM, B1 fixed persona, B2 B1+memory baseline. Record model revision, prompt, seed when supported, token budget, environment, sampling parameters and failures.
R2: G1 B2+explicit cognitive/motivation/state mechanisms. Use factorial ablation per component where feasible; compare token-matched and budget-matched controls; no instruction leakage (do not label desired trait behavior).
R3: G2 G1+reflection and evolution; identical initial forks exposed to different experiences, no-event controls, repeated trials, check spurious drift. Evaluate memories for fidelity and causal grounding; test correction and rollback.
R4: portability and bounded service choice; compare same genome across models, measure retained/changed preferences; support neutral rest/decline and explain observed behavior.
Metrics: preregister directional effects, behavioral distributions, stability/adaptation, event-grounded change, memory precision, calibration of unknowns, inter-rater agreement, cost/latency and zero unauthorized external effects. Use independent evaluator and held-out tests; human baseline only with explicit consent. Report intervals, sample size/power justification, failed hypotheses; do not infer consciousness. Use user-free synthetic simulations first.
## Deliverables and exit
R0 review is mandatory; then schema, validator, minimal experiment harness, baselines, tests, public synthetic data, reports and versioned contract release. Move to R2 only after repeatable B0–B2; move to Runtime/World integration only after reviewed evidence that added complexity improves a predeclared outcome or serves an explicit feature goal. No fixed deadline or arbitrary accuracy target. Repo structure proposed: docs/research, schemas, experiments, fixtures, reports, src, tests. Implementation assigned elsewhere.
