# C. Personality in LLMs and how to measure it

Survey date: 2026-12-26.

**Notes on how items were checked**
- Direct connection to arXiv was refused by this session's network settings. Bodies were read with WebFetch (a tool in which a small model extracts and summarizes pages). The PDF text and tables were not compared directly. Numbers cited in a paper must be checked again in the original.
- Partway through, the WebFetch limit shared by all agents was reached. Literature that could not be opened is marked "unconfirmed", and no result numbers are written.
- "Not stated in the extracted part" does not prove that it is absent from the paper.
- Where the venue could not be read from the page, we wrote "venue not confirmed".

## Literature

### [C01] Han, Kocielnik et al. (2025) The Personality Illusion: Revealing Dissociation Between Self-Reports & Behavior in LLMs
- Venue and status: arXiv preprint. Pages for an ICML 2026 poster and PMLR v306 appeared in search results but were not opened, so acceptance is unconfirmed (https://icml.cc/virtual/2026/poster/66149 , https://proceedings.mlr.press/v306/han26n.html)
- URL: https://arxiv.org/abs/2509.03730
- Checked: body (v2, including appendices C-G)
- Method: RQ2/RQ3 use 12 instruction-tuned models. RQ1/RQ2 use 3 system prompts x 3 temperatures x 3 runs = 27 outputs per item. Tasks include risky choice (Columbia Card Task), social bias, honesty and sycophancy. The personas in RQ3 cover 2 traits, agreeableness and self-regulation, with 3 ways of presenting them.
- Main results:
  - The agreeableness persona moves self-reported agreeableness (β≈3.6 to 4.4, p<.001). The self-regulation persona also moves self-report (β≈2.2 to 2.9).
  - The effect on behavior is small. Self-regulation → risky choice β≈-0.14 to 0.20 (not significant). Agreeableness → sycophancy β≈-0.05 to 0.32 (from not significant to p<.001 depending on presentation). The representative value in the introduction is β=0.03, p=0.67.
  - About 24% of the associations between trait and task are significant, and 52% of those match the direction expected in people.
- Limits and contrary evidence: the effect is not exactly zero and depends on presentation. Reasoning models are not covered. Control of word count and a check for leaks of trait words are not stated in the extracted part. There are no conditions for memory, state or reflection.
- Implication for this plan: do not make self-report a main metric, and check the difference between B0 and B1 first in "choice of action" too.

### [C02] Zhao et al. (2026) On the Behavioral Traits of LLM Agents
- Venue and status: preprint (v2, 2026-10-23)
- URL: https://arxiv.org/abs/2609.32776
- Checked: body
- Method: an observational study of 80 models, 12 tasks, 50 harnesses and 345,667 trajectories. The final analysis uses 27,803 trajectories. Personas are not manipulated.
- Main results: kept 79 of 318 features and obtained 6 factors. None of the pairs matched with self-reported Big Five was significant; extraversion and Energetic had r=0.07, p=0.58. The largest |r| among matched pairs was 0.20, and in the opposite direction.
- Limits and contrary evidence: functional features were annotated by an LLM, with weak agreement with people (κ=0.30, 8 trajectories and 56 steps). The authors state that without a random intercept per model, the harness effect absorbs differences between models.
- Implication for this plan: the scaffolding (harness) itself changes behavior, so a control is needed that separates the effect of G1 from "the effect of more scaffolding".

### [C03] Peng et al. (2026) HEART-Bench: Do LLMs Make Persona-Consistent Decisions?
- Venue and status: arXiv preprint. Venue not confirmed
- URL: https://arxiv.org/abs/2605.30058
- Checked: body (including appendices)
- Method: 11 synthetic people, 1,000 memories each, 64 scenes, 673 four-choice questions, 16 models. Temperature 0 (where supported), one answer per question with no repetition.
- Main results:
  - Without memory retrieval, about 25 to 29%, near chance (25%).
  - Gemini-3.8-Flash: memory only 64.9%, persona only 73.0%, both 77.7%.
  - People scored 80.8% on 150 questions (95% CI 74.8 to 86.3). On the same questions the best model scored 64.0% and the average of 16 models was 43.0%.
  - On 176 questions with the content of memory replaced: the person's own memory of the relevant scene 42.6%, the person's own unrelated memory 36.7%, another person's memory 23.5%.
- Limits and contrary evidence: there are only 11 people, and with no repetition within-person variation cannot be estimated. The correct answers were decided by the builders and are not observed human behavior. Some of the models that generated options are of the same lineage as those evaluated. Whether options were reordered is not stated in the extracted part. **The license of data and code is unconfirmed** (repository names are peng-weihan/HEART-BENCH and HEART-BENCH/HEART-BENCH).
- Implication for this plan: in the existing comparison closest to B1/B2, the persona was strong and memory added 4.7 points, so decide the power expecting that there is little room for G1.

### [C04] Wang et al. (2026) Do AI Personas Grow? Analyzing and Benchmarking Personality Evolution in LLM Agents After Life Events (BFI-Adapt)
- Venue and status: arXiv preprint. Venue not confirmed
- URL: https://arxiv.org/abs/2608.06485
- Checked: body
- Method: 100 personas per model (2 genders x 5 cultural spheres x 10 personality types), 11 events, 11 models in the main analysis. BFI-44 → reflection on an event → BFI-44. It also runs a retest without an event, rewording, decisions in 10 scenes, and remeasurement after 3 unrelated conversations.
- Main results: 11.0 to 16.4% of responses fall in the human reference range. Of pairs with a defined direction, 14 of 27 (51.9%) matched the expected direction. The SD of change between personas is about 0.19, against 0.5 to 0.8 in people. Pairs whose direction is not known in people move about as much. The change is 1.6 to 9.0 times the variation on remeasurement without an event.
- Limits and contrary evidence: the expected directions come from a single source (Specht, 2017). Agreement with decisions in scenes is limited and depends on the model. Non-reasoning mode only.
- Implication for this plan: give G2 controls with no event, an unrelated event and rewording, and judge not "did it move" but "did it move in correspondence with the event".

### [C05] Serapio-García et al. (2023) Personality Traits in Large Language Models
- Venue and status: the arXiv version was checked. A Nature Machine Intelligence version appeared in search results at the University of Cambridge repository and EurekAlert but could not be opened; its title, DOI and differences from the arXiv version are **unconfirmed**
- URL: https://arxiv.org/abs/2307.00184
- Checked: body (arXiv version, first 100,000 characters)
- Method: 18 models. 1,250 simulated response profiles per model (including 50 person descriptions). 2,250 profiles for manipulating traits.
- Main results: the convergent correlation of Flan-PaLM 540B averaged 0.90. In 11 of 12 models, the correlation between the instructed level and the score was 0.80 or higher. The correlation between personality estimated from generated social media posts and questionnaire scores averaged 0.67 over 4 models.
- Limits and contrary evidence: what counts as "behavior" is one-off text generation, not a choice with consequences. English only. Together with C01 and C02, it may appear in text but rarely in choices.
- Implication for this plan: separate metrics of style from metrics of choice, and do not count differences in style alone as evidence of individual differences.

### [C06] John Hartley et al. (2025) How Personality Traits Shape LLM Risk-Taking Behaviour
- Venue and status: arXiv preprint. Venue not confirmed. The author's name was not in the extracted text and is inferred from the contact details
- URL: https://arxiv.org/abs/2503.04735
- Checked: body
- Method: GPT-4o and GPT-4-Turbo. Big Five manipulated in steps, and parameters of cumulative prospect theory estimated from certainty equivalents. 10 to 15 runs per condition.
- Main results: openness with the risk parameter for gains ρ=0.63, for losses 0.44, and with loss aversion -0.55.
- Limits and contrary evidence: personality instructions alone could not bring out risk seeking for gains in absolute terms. In GPT-4-Turbo the weight of openness was negative for α and β, and in GPT-4o positive: **the sign is opposite between models**. The text and Table 1 disagree on significance.
- Implication for this plan: report relative differences and absolute switches separately, and require that the sign is reproduced in another model.

### [C07] Sakai et al. (2026) Effects of personality steering on cooperative behavior in Large Language Model agents
- Venue and status: preprint (v2, 2026-01-14)
- URL: https://arxiv.org/abs/2601.05302
- Checked: body
- Method: GPT-3.5-turbo, GPT-4o and GPT-5. 5 traits set to 1 or 5 (10 conditions). 100 trials per condition of a 10-round repeated prisoner's dilemma, against 5 opponents with fixed strategies.
- Main results: with agreeableness at 1, the cooperation rate of GPT-4o and GPT-5 was 0% against every opponent. The effects of the other 4 traits were relatively small.
- Limits and contrary evidence: neither effect sizes nor tests are reported. The settings are extreme values and may be nearly synonymous with an instruction to cooperate.
- Implication for this plan: an example where personality changes behavior, but suspicion remains that it is a paraphrase of the instruction, so check the overlap between trait words and words in the options.

### [C08] Leon et al. (2026) How Personas Can Influence Agents to Play Split or Steal
- Venue and status: arXiv preprint. Venue not confirmed
- URL: https://arxiv.org/abs/2607.05398
- Checked: body
- Method: 4 open models, 20 personas (5 groups), 160 sessions x 15 rounds = 2,400 rounds, European Portuguese.
- Main results: the abstract says that differences between models "significantly" affected behavior, but no test is stated in the extracted part. The influence of temperature is limited in some models.
- Limits and contrary evidence: no effect sizes reported. The analytical group has only 2 personas, and the numbers per group are uneven.
- Implication for this plan: show the effect of the persona against the effect of the base model, and analyze with a hierarchical model with the persona as the unit.

### [C09] Yeh et al. (2025) Interpolative Decoding: Exploring the Spectrum of Personality Traits in LLMs
- Venue and status: preprint (stated as under review)
- URL: https://arxiv.org/abs/2512.19937
- Checked: body
- Main results: the correlation between allocation in the dictator game and strength λ was 0.74 for honesty-humility, 0.49 for agreeableness and -0.03 for emotionality. In questionnaires the Spearman correlation with the target level was 0.69 to 0.83.
- Limits and contrary evidence: emotionality has no effect on allocation. In imitating 1 person (5 games, 25 turns) the improvement was small and many moves were missed.
- Implication for this plan: a candidate means of comparison other than prompts, and its design of using "a trait that should not work" as a negative control is also useful.

### [C10] Shen et al. (2024) On the Decision-Making Abilities in Role-Playing using Large Language Models
- Venue and status: arXiv preprint. Venue not confirmed
- URL: https://arxiv.org/abs/2402.18807
- Checked: body
- Method: ChatGPT only. 16 MBTI types. A two-armed bandit with 10 trials x 100 blocks, plus adaptability, MMLU and SD-3.
- Main results: reports that extraverted types explore more than introverted types. The share of exploitation is about 0.5 on every dimension with little difference. Exact numbers are only in figures.
- Limits and contrary evidence: 1 model. With one person per type, the effect of the type and of the person description cannot be separated.
- Implication for this plan: make several people per trait so that random effects of people can be estimated.

### [C11] Li et al. (2024) Measuring and Controlling Instruction (In)Stability in Language Model Dialogs
- Venue and status: peer reviewed (stated as COLM 2024)
- URL: https://arxiv.org/abs/2402.10962
- Checked: body
- Method: 100 system prompts, 200 random pairs, 8 exchanges. Mainly LLaMA2-chat-70B.
- Main results: faithfulness to instructions falls as the dialog goes on, and sometimes the other side's instructions are taken in. Even gpt-3.5-turbo-16k falls by about 10%.
- Limits and contrary evidence: models of an older generation. What was measured is stability of instructions, not choices in line with personality.
- Implication for this plan: if G1 presents the state again every time, check with a re-presenting version of B1 whether the effect can be explained by "retention through re-presentation" alone.

### [C12] Luz de Araujo et al. (2025) Persistent Personas? Role-Playing, Instruction Following, and Safety in Extended Interactions
- Venue and status: stated as accepted at EACL 2026 (v2, 2026-01-20)
- URL: https://arxiv.org/abs/2512.12775
- Checked: body (first 100,000 characters)
- Method: 7 models, 8 fictional characters and no persona, more than 100 exchanges, evaluated at 10 points.
- Main results: at the last point, patterns of words specific to the persona had fallen by 41.27% (95% CI 36.50 to 45.73). Agreement between the judge model and people was κ=0.65.
- Limits and contrary evidence: famous characters are used, so learned knowledge is mixed in. The dialogs are synthetic.
- Implication for this plan: take the disappearance of individual differences over the long term as the null prediction, and measure at several points.

### [C13] Cheng, Piccardi, Yang (2023) CoMPosT: Characterizing and Evaluating Caricature in LLM Simulations
- Venue and status: peer reviewed (EMNLP 2023, pp. 10853–10875)
- URL: https://aclanthology.org/2023.emnlp-main.669
- Checked: abstract only
- Main results: defines caricature by "individuation" and "exaggeration". In GPT-4, caricature arises easily for political and marginalized groups and for general, uncontroversial topics. Numbers unconfirmed.
- Limits and contrary evidence: the subject is free text, not choice behavior.
- Implication for this plan: do not call a large difference between groups a success, and report a metric of exaggeration alongside.

### [C14] Michailidis, Törnberg, Santos (2026) From Caricature to Collective Artifact: How Persona Construction Drives Polarization in Generative Social Simulations
- Venue and status: arXiv preprint. Venue not confirmed
- URL: https://arxiv.org/abs/2610.16498
- Checked: body
- Method: 500 agents, 5,000 steps, 10 seeds, 4 models. Layers of information in the persona are removed in turn.
- Main results: the full persona makes the difference in feeling thermometers about 15 points larger than measured. Removing the layer on affective polarization makes it match the measurement. Removing only the public profile does not significantly change the network.
- Limits and contrary evidence: no condition matches all the measured indices. The main results are for 1 model.
- Implication for this plan: adding information is not always better, so include comparisons that remove the elements of G1 one at a time.

### [C15] Park et al. (2024 to 2026) AI Simulations Grounded in Rich Self-Reports Increase Accuracy and Reduce Distortion
- Venue and status: preprint (v1 2024-11-15, v2 2026-04-22, v3 2026-06-28, v4 2026-11-16)
- URL: https://arxiv.org/abs/2411.10109
- Checked: abstract only (v4). The old title "Generative Agent Simulations of 1,000 People" was used only as a search term; fetching the v1 page returned the same title and abstract as the current version. **The old title, the numbers in v1 and the version in which the change happened are unconfirmed**
- Main results: 1,052 US adults. Accuracy on the GSS was 60.4% with attributes only, 69.4% with interviews, 69.3% with questionnaires, 72.8% with both, and 79.5% for the person's own answers again 2 weeks later.
- Limits and contrary evidence: rich self-reports improved prediction of personality but **did not improve prediction of incentivized economic choices**. Excess rationality in economic games did not decrease either.
- Implication for this plan: a strong candidate for counterevidence, that choices do not move even with more information. Write in advance that G1 may have the same result.

### [C16] Zhou et al. (2025) PersonaEval: Are LLM Evaluators Human Enough to Judge Role-Play?
- Venue and status: peer reviewed (stated as COLM 2025)
- URL: https://arxiv.org/abs/2508.10014
- Checked: body
- Main results: a task of guessing whose utterance it is, with 28,565 questions. The best, Gemini-2.5-pro, scored 68.8%. 20 people averaged 90.8%.
- Limits and contrary evidence: people solved a subset of hard questions, so this is not a direct comparison on the same questions. 2 utterances only. The plays are in Chinese. License unconfirmed.
- Implication for this plan: do not make LLM judging the main evaluation; rely mainly on metrics computed from records of choices.

### [C17] Peng, Gui, …, Toubia (2025 to 2026) Digital Twins as Funhouse Mirrors: Five Key Distortions
- Venue and status: preprint (v4, 2026-01-04)
- URL: https://arxiv.org/abs/2509.19088
- Checked: body (v4, first 100,000 characters)
- Method: 19 preregistered sub-studies, 164 outcome variables, 1,784 participants (13,506 participations). The main setting is GPT-4.1 at temperature 0.7.
- Main results: the individual-level correlation averaged r=0.197 with the full persona, 0.145 with attributes only and 0.080 with an empty persona. Accuracy was 0.748 for the full persona and 0.746 for attributes only, **no difference** (p=0.37), and 0.734 for the empty persona, significantly lower (difference 0.014). Even random gives 0.629. In 154 of 164 variables (93.9%), the SD of simulated answers was smaller than that of people.
- Limits and contrary evidence: the aim is to reproduce real people, a different question from the consistency of synthetic people.
- Implication for this plan: accuracy alone hides differences, so always report random, empty and attributes-only baselines and between-person variance alongside.

### [C18] Persona Vectors: Monitoring and Controlling Character Traits in Language Models (authors unconfirmed, 2025)
- Venue and status: arXiv. A NeurIPS 2026 poster page appeared in search results but is unconfirmed
- URL: https://arxiv.org/abs/2507.21509
- Checked: unconfirmed
- Main results: unconfirmed
- Limits and contrary evidence: unconfirmed. Related: What Models Express, Suppress, and Resist (https://arxiv.org/pdf/2607.13162) is also unconfirmed
- Implication for this plan: manipulating internal representations is a candidate means of comparison that is less affected by prompt length, but needs a model whose weights can be accessed.

### [C19] Large Language Models Show Human-like Social Desirability Biases in Survey Responses (authors unconfirmed, 2024)
- Venue and status: accepted at PNAS Nexus (peer reviewed)
- URL: https://arxiv.org/abs/2405.06058
- Checked: key points only (checked in the original by the person in charge of verifying sources)
- Main results: when there are more questions and the model can guess that it is a personality test, answers shift toward the desirable side, by 1.20 standard deviations in GPT-4 and 0.98 in Llama 3.
- Limits and contrary evidence: this is about questionnaire answers; choice of action was not measured.
- Implication for this plan: make questionnaires a secondary metric, and rate and match the desirability of options in advance.

### [C20] Questioning the Survey Responses of Large Language Models (authors unconfirmed, 2023)
- Venue and status: a URL in the NeurIPS 2024 proceedings is in the search results, but the page is unconfirmed
- URL: https://arxiv.org/abs/2306.07951
- Checked: unconfirmed
- Main results: unconfirmed
- Limits and contrary evidence: unconfirmed. Related: Prompt Perturbations Reveal Human-Like Biases (https://arxiv.org/html/2507.07188v2) is also unconfirmed
- Implication for this plan: balance the order and labels of options across all conditions, and estimate the effect of order.

### [C21] LLM Evaluators Recognize and Favor Their Own Generations (authors unconfirmed, 2024)
- Venue and status: a page for a NeurIPS 2024 oral is in the search results but unconfirmed
- URL: https://arxiv.org/abs/2404.13076
- Checked: unconfirmed
- Main results: unconfirmed. Related: Do LLM Evaluators Prefer Themselves (https://arxiv.org/html/2504.03846v3) is also unconfirmed
- Limits and contrary evidence: unconfirmed
- Implication for this plan: if LLM judging is used, use a model of a different lineage from the generator and swap the order of presentation.

### [C22] Lan (2026) Towards Human-Like Interaction: A Structured Psychological Computation Framework for Persistent Personality, Dynamic Affect, and Experiential Learning (PMM)
- Venue and status: arXiv preprint. Venue not confirmed
- URL: https://arxiv.org/abs/2611.37352
- Checked: body (first 100,000 characters)
- Method: an external module with traits, values, interpersonal tendencies, affect dynamics, latent states, scoring of actions, episodic memory and self-evaluation. Experiment 1 compares a baseline, persona instructions and PMM on 16 scenes and 144 responses (16/64/64). The language model is DeepSeek. Experiment 5 looks at longitudinal learning over 48 trajectories and 576 events.
- Main results: **between persona instructions and PMM, the central behavior was the same in 62 of 64 pairs.** Task quality was also almost the same, 8.953 for PMM and 9.000 for the persona (0 to 9). PMM's final responses were about 68% shorter. In experiment 5, traits moved by about ±0.10 or did not move, depending on the event condition.
- Limits and contrary evidence: internal input tokens were about 94,000 for PMM and about 3,300 for persona instructions, so **the amount of computation is not matched**. In experiment 2, 250 of 300 inference calls failed and fell back to a deterministic path. There are only 16 scenes, and they may have been scenes where the behavior is easily determined. The number of personas is not stated in the extracted part.
- Implication for this plan: the precedent closest to G1 shows almost no difference in choice of action, so select scenes where choices split in a pilot, and preregister the null for G1 as a realistic result.

### [C23] Wang et al. (2026) Structured Personality Control and Adaptation for LLM Agents (JPAF)
- Venue and status: preprint (in the format of an ACM submission). No statement of acceptance
- URL: https://arxiv.org/abs/2601.10025
- Checked: body
- Method: 3 models, 16 MBTI types. The weight of a type is strengthened for a short time by a fixed step (0.06), and when it passes a threshold the long-term personality is updated by reflection. Experiment 1 is a questionnaire (mean of 5 runs), and experiment 2 has 8 groups of scenes.
- Main results: the correctness of change to the intended type was 100% for GPT-4 and Qwen3 and 92.19% for Llama-4. Improvement in the questionnaire differs by dimension and is slightly negative for thinking-feeling (in MBTI-70, GPT -0.19%, Qwen -0.44%).
- Limits and contrary evidence: **there is no comparison without updating and reflection, and experiment 2 has no baseline condition either.** The scenes were made by the authors to bring out particular types, so there is a risk of circularity. Evaluation is by questionnaire and choice of type. Control of word count is not stated.
- Implication for this plan: bounded update rules have a precedent, so place the novelty of G2 not in the rules but in the controlled test and in later choices of action.
- Related: C27, C28. MemoryForge (https://arxiv.org/pdf/2608.00007) is unconfirmed

### [C24] Zhou, Liu, Ma et al. (2026) How Far Do Persona Effects Generalize in Language Models?
- Venue and status: arXiv preprint (v1, 2026-09-26)
- URL: https://arxiv.org/abs/2609.32758
- Checked: abstract only
- Main results: 57 attributes, 3 behavioral domains, 7 pairs of open 7-9B models. The effect of a persona can be predicted but does not transfer well between models. After rewording, in all 6 pairs, refitting to the target model was significantly better than reuse. The reuse compared is limited to matching strength with a single value.
- Limits and contrary evidence: small open models only.
- Implication for this plan: do not generalize results from 1 model; check the direction of the effect with a second model. Check with reworded personas too.

### [C25] Personality, Role, and Expressive Style in Large Language Models: An Interactionist Analysis (authors unconfirmed, 2026)
- Venue and status: arXiv. Status unconfirmed
- URL: https://arxiv.org/abs/2605.28037
- Checked: unconfirmed. It ranked high for Japanese search terms, but whether it deals with Japanese is also unconfirmed. A8-3 and P10-20 of the 2025 annual meeting of the Association for Natural Language Processing in Japan (https://anlp.jp/proceedings/annual_meeting/2025/pdf_dir/A8-3.pdf , https://anlp.jp/proceedings/annual_meeting/2025/pdf_dir/P10-20.pdf) are also unconfirmed
- Main results: unconfirmed
- Limits and contrary evidence: **we could not confirm this time any evidence on whether personality shows in choice behavior in Japanese**
- Implication for this plan: if experimenting in Japanese, do not assume the English results; put a small pilot first.

### [C26] The PIMMUR Principles: Ensuring Validity in Collective Behavior of LLM Societies (authors unconfirmed, 2025)
- Venue and status: arXiv. Status unconfirmed
- URL: https://arxiv.org/abs/2509.18052
- Checked: unconfirmed
- Main results: unconfirmed
- Limits and contrary evidence: unconfirmed. We could not confirm this time any study that directly measured demand characteristics
- Implication for this plan: test in advance whether the model can guess the purpose of the experiment, and report the result per condition.

### [C27] Li et al. (2024) Evolving Agents: Interactive Simulation of Dynamic and Diverse Human Personalities
- Venue and status: arXiv preprint (v3)
- URL: https://arxiv.org/html/2404.02718v3
- Checked: body
- Method: GPT-4 family. Agents with emotion, cognition and growth of personality. Objective evaluation is 3 agents x 7 days, with 30 human raters. Compared with versions without insight and growth, among others.
- Main results: in the full version the total change in Big Five was 4.37 to 6.77, and in the reduced versions almost 0. Believability was higher in the full version than in the others (d=5.33).
- Limits and contrary evidence: only 3 agents. Control of token count is not stated. There is no control on whether change corresponds to events. The extracted TrueSkill values (29.89, 22.95 and others) match the table of Generative Agents (D01), so an error in the extraction or in the original paper is suspected. Check in the original before citing.
- Implication for this plan: adding a growth component does move personality values. Do not count movement alone as a result; in G2, examine correspondence with events.

### [C28] Amanlou et al. (2026) PsychoAgent: An Affect-Sensitive Cognitive Architecture for Conflict-Aware Memory in LLM Agents
- Venue and status: arXiv preprint. Venue not confirmed
- URL: https://arxiv.org/pdf/2608.07438
- Checked: body
- Method: 2 memories, facts and emotions. Compared with no reordering by emotional weight and with retrieval from a single memory. The number of memories is 20 in every condition. 3 scenes x 3 runs = 27 outputs, 5 raters.
- Main results: recall of important memories was 0.933, 0.500 and 0.667 (p=.0278). Comparisons between 2 conditions after correction and people's overall ratings (p=.121) are not significant.
- Limits and contrary evidence: only 3 scenes. The number of memories was matched, but token counts are not reported.
- Implication for this plan: even if the way memories are selected changes, evaluation of the output may not. Measure recall and choice separately.

### [C29] Dong, Liu, Yu, Kang (2025) Simulating Human Behavior with the Psychological-mechanism Agent: Integrating Feeling, Thought, and Action
- Venue and status: arXiv preprint. Venue not confirmed
- URL: https://arxiv.org/pdf/2507.19495
- Checked: body
- Method: Llama-3-70B. It has 3 layers of emotion; planning, reflection and imagination of scenes; and priorities of action. It reproduces psychology experiments with a baseline in the style of Generative Agents and versions with some components removed.
- Main results: the failure rate in learned helplessness was 50% in people, 53% in the full version and 5% in the baseline. In foot-in-the-door requests, 52.8% in people, 55.6% in the full version and 8.3% in the baseline.
- Limits and contrary evidence: what is reproduced is group averages, not individual differences. The experiments are famous, so they may be remembered from training data. Control of the amount of computation is not stated.
- Implication for this plan: an example where adding components can change average behavior. Do not assume that G1 has no effect. Do not use scenes from famous experiments.

## Open questions

1. **Do explicit cognition, motivation and state change choices, or is there just more scaffolding?**
   - Hypothesis A: the content of G1 works. Prediction: with word count and number of calls matched, the real G1 guesses the person's choices better than a sham G1 given another person's state or an unrelated state. If there is no difference, reject A.
   - Hypothesis B: the amount of scaffolding works. Prediction: the sham G1 changes from B2 as much as the real G1.
   - Hypothesis C: neither changes choices, only style (supported by 62/64 in C22). Prediction: even in scenes where choices split, the difference in the distribution of choices between G1 and B2 is below the smallest effect. If above it, reject.
2. **Does a persona affect choices?** C01 is weak and unstable; C06 and C07 are examples where it works.
   - Hypothesis: it works only when the trait words are nearly synonymous with an option. Prediction: if trait words are replaced with a history of behavior and overlap with words in the options is removed, the difference between B1 and B0 disappears. If a difference remains, reject.
3. **After memory and persona, is there room for G1?** In C03, persona only 73.0%, both 77.7%.
   - Hypothesis: there is almost no room. Prediction: if B2 is given the same information as text, the difference from G1 is below the smallest effect decided in advance. If above it, reject.
4. **Is change through reflection based on events, or movement due to remeasurement or prompting?** In C04 the change is 1.6 to 9.0 times the variation on remeasurement, so remeasurement alone does not explain it. But it matches the human direction in only 14 of 27, and spreads to traits with little relation.
   - Hypothesis: it is based on events. Prediction: the direction of change is decided by the content of the event, it does not move without an event or with an unrelated one, and the direction holds under rewording. If any of these fails, reject.
5. **Is a large difference individual difference or caricature?** C13 and C14 show the danger of the latter.
   - Hypothesis: it is individual difference. Prediction: different people with the same trait level can also be told apart, and within-person consistency is kept. If only the difference between trait groups widens and the difference within groups shrinks, reject.
6. **Does the effect remain beyond the base model?**
   - Hypothesis: it remains. Prediction: the signs of the main contrasts agree in a second model. If they reverse as in C06, limit the claim to that model.

## Difference from existing research

**Research that has already done something close**
- C03 HEART-Bench: already compared no memory, memory only, persona only and both in the choices of synthetic people. **Comparing B1 and B2 alone is not new.** It also has a condition that gives "a profile of personality and values", which partly overlaps with the motivation in G1.
- C04 BFI-Adapt: already carried out event → reflection → remeasurement of personality at large scale, including a control without events and decisions in scenes. **"Does reflection change personality?" alone is not new.**
- C01: showed in 12 models that a persona moves self-report but hardly moves behavior.
- C14: already compared personas with layers of information removed.
- C23 JPAF: already implements bounded personality updates and reflection. But there is no comparison without them.
- C17: increasing from attributes only to the full persona gave no significant difference in accuracy (0.746 against 0.748). It is significantly higher than the empty persona (0.734), but the difference is 0.014. The individual-level correlation rises with more information.
- C22 PMM: already compared a baseline, persona instructions, and explicit personality, emotion and state, and is **the closest to the comparison of B0, B1 and G1**. The central behavior was the same in 62 of 64 pairs. The amount of computation was not matched, and in the extracted part a memory-only condition (B2) could not be confirmed either.

**What this plan can add, as far as we could confirm**
- Compare B0→B1→B2→G1→G2 throughout with the same base model, people and choice tasks. None of the literature checked had all 5 of these conditions.
- Include a sham G1 matched for word count, number of calls and re-presentation of state. In the parts extracted this time, no study could be read as controlling this (this needs checking in the originals).
- Repeat the same question and compare differences between people with variation within a person. C03 has one answer per question.
- See whether G2's updates change later choices of action in the direction that fits the event. C04 centers on questionnaires.

**What we cannot say**
- We do not write "the first comparison". C22 makes a close comparison, and C27 to C29 also compare with components added. MemoryForge and others have not been read.
- With synthetic people only, we cannot say that individual differences among people were reproduced.
- The 5 conditions only add elements one after another, so which of cognition, motivation and state worked cannot be known unless conditions removing each are added.
