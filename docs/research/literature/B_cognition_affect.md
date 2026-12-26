# B. Human cognition, memory, emotion, identity and relationships

Survey date 2026-12-26. Bodies and abstracts were read through WebFetch (with summaries by a small model), and the original PDFs were not compared by eye. The originals must be checked before citing.
**What "checked" means** — body: the page of the paper's full text was opened / abstract only: only the abstract or record page / unconfirmed: only its location was found by search and the page could not be opened (fetch limit, bot check screen or empty page). Unconfirmed items have no numbers, and their content is a provisional description from general knowledge. All "Implications" and "Open questions" are interpretations of this document, not claims of the literature.

## Attention and working memory

### [B01] Cowan, N. (2010) The Magical Mystery Four: How is Working Memory Capacity Limited, and Why?
- Venue and status: Current Directions in Psychological Science 19(1), 51–57 (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC2864034
- Checked: body
- Main results: the central storage capacity of young adults is about 3 to 5 chunks, smaller than Miller's 7±2. The estimate for 7-year-olds is about 1.5, and for older children and adults about 3.0.
- Limits and contrary evidence: this value is for controlled conditions that suppress rehearsal, grouping and sensory memory. The reason for the limit is called "unknown", and there is a debate with the view that, rather than a fixed capacity, attention resources are spread thinly over all items.
- Implication for this plan: a design that narrows the number of items that can be referred to at once to 3 to 5 is a starting point, but a "chunk" does not correspond to an LLM's token count, so capacity should be varied as a manipulated variable.

### [B02] Cowan, N. (2001) The magical number 4 in short-term memory
- Venue and status: Behavioral and Brain Sciences (peer reviewed, with open commentary)
- URL: https://pubmed.ncbi.nlm.nih.gov/11515286/
- Checked: unconfirmed (the abstract did not appear because of a bot check screen)
- Main results: as cited by B01, it argued that mathematical models of problem solving tend to settle at about 4 items.
- Limits and contrary evidence: same as B01.
- Implication for this plan: cite mainly B01, which was checked.

## Kinds of memory, forgetting and consolidation

### [B03] Renoult, L. et al. (2019) From Knowing to Remembering: The Semantic–Episodic Distinction
- Venue and status: peer-reviewed review (journal to be confirmed)
- URL: https://pubmed.ncbi.nlm.nih.gov/31672430/
- Checked: unconfirmed
- Main results: (provisional) a review taking the position that episodic and semantic memory are not completely separate systems but depend on each other.
- Limits and contrary evidence: unconfirmed. The original source on procedural memory was not obtained this time and remains missing.
- Implication for this plan: treat dividing stores into "events", "general knowledge" and "procedures" as an engineering convenience, and do not lean too much on human evidence to justify it.

### [B04] Anderson, J. R. & Schooler, L. J. (1991) Reflections of the Environment in Memory
- Venue and status: Psychological Science 2(6) (peer reviewed)
- URL: https://www.psychologicalscience.org/journals/psychological-science/j.1467-9280.1991.tb00174.x/
- Checked: abstract only
- Main results: reports that in newspaper headlines (New York Times), parents' speech and email, the probability that an item is needed next follows the frequency, recency and pattern of its past appearances, in the same form as the practice, retention and spacing effects of memory.
- Limits and contrary evidence: the match between environmental statistics and memory curves is consistent with an adaptive explanation but does not prove a mechanism. Exponents and fits are not given because the body was not read.
- Implication for this plan: decide retrieval priority by the need probability "recency x frequency", and estimate its distribution from the character's environment log.

### [B05] Murre, J. M. J. & Dros, J. (2015) Replication and Analysis of Ebbinghaus' Forgetting Curve
- Venue and status: PLOS ONE (peer reviewed, open access)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC4492928
- Checked: body (except part of the end)
- Main results: savings were 0.472 at 20 minutes, 0.373 at 1 hour, 0.276 at 9 hours, 0.317 at 1 day, 0.230 at 2 days, 0.168 at 6 days and 0.041 at 31 days. It reports that Ebbinghaus's curve was replicated.
- Limits and contrary evidence: **the only participant was one of the authors (a man aged 22)**; the material was nonsense syllables, about 70 hours over 75 days. The rise at 1 day is only suggestive.
- Implication for this plan: do not reuse the numbers as a character's forgetting rate. There are no grounds to generalize to meaningful personal events, so treat forgetting in a sensitivity analysis of "present, absent, speed".

### [B06] Kumaran, D., Hassabis, D. & McClelland, J. L. (2016) What Learning Systems do Intelligent Agents Need? Complementary Learning Systems Theory Updated
- Venue and status: Trends in Cognitive Sciences (peer-reviewed review; what was read is the authors' final manuscript)
- URL: https://web.stanford.edu/~jlmcc/papers/KumaranHassabisMcClelland16FinalMS.pdf
- Checked: body (except part of the end)
- Main results: argues that 2 systems are needed, a fast hippocampal system and a neocortical system that learns structure. The updates are that the neocortex too can learn quickly when information fits an existing schema, and that replay can be biased toward rewarding or novel events and so reweight the statistics of experience.
- Limits and contrary evidence: evidence on replay is mainly from rodents. What happens to hippocampal traces after consolidation and the conditions for rapid consolidation are listed as unsolved. Whether inference happens at encoding or at retrieval is not distinguished either.
- Implication for this plan: rewriting "events → beliefs" by reflection can be made a testable rule: the better an event fits existing beliefs the faster, and the more it contradicts them the more repetition is needed.

## Association, reconstruction and autobiographical memory

### [B07] Collins, A. M. & Loftus, E. F. (1975) A spreading-activation theory of semantic processing
- Venue and status: Psychological Review 82, 407– (peer reviewed)
- URL: https://typeset.io/papers/a-spreading-activation-theory-of-semantic-processing-4e28t5lvm7
- Checked: unconfirmed
- Main results: (provisional) a theory in which activation spreads over a network of concepts and speeds up the processing of related concepts.
- Limits and contrary evidence: B08 explains the same priming phenomena without spreading activation.
- Implication for this plan: "because people do it" is a weak reason to implement graph spreading; a gain over simple similarity search has to be shown.

### [B08] Ratcliff, R. & McKoon, G. (1988) A Retrieval Theory of Priming in Memory [opposing view]
- Venue and status: Psychological Review 95(3), 385–408 (peer reviewed)
- URL: https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_78369153
- Checked: abstract only
- Main results: explains phenomena taken as evidence of spreading activation by assuming that cue and target are matched against memory at retrieval as a "compound cue". It claims that 2 experiments on the range and decay of priming support this view.
- Limits and contrary evidence: the later debate (mediated priming and so on) could not be read this time.
- Implication for this plan: vector search that matches "current situation + candidate for recall" together is close to the compound-cue view, and is a mandatory control for a spreading graph.

### [B09] Loftus, E. F. (2005) Planting misinformation in the human mind: A 30-year investigation of the malleability of memory
- Venue and status: Learning & Memory 12(4), 361–366 (peer-reviewed review)
- URL: https://pubmed.ncbi.nlm.nih.gov/16027179/
- Checked: abstract only
- Main results: summarizes findings that misinformation after the event damages memory of the past. It covers conditions of susceptibility, the effect of warnings, what becomes of the original trace, and the formation of beliefs about complex events that never happened.
- Limits and contrary evidence: the abstract has no effect sizes. How frequent rich false memories are is disputed in B10 and B11.
- Implication for this plan: store the original log (immutable) and the recalled version (mutable) separately, and measure the difference as "reconstruction".

### [B10] Murphy, G. et al. (2023) Lost in the mall again: a preregistered replication and extension of Loftus & Pickrell (1995)
- Venue and status: peer reviewed (journal to be confirmed)
- URL: https://pubmed.ncbi.nlm.nih.gov/37017540/
- Checked: abstract only
- Main results: preregistered, N=123 (about 5 times the original study). As judged by the researchers, 35% reported a false memory (25% in the original).
- Limits and contrary evidence: see B11.
- Implication for this plan: the rate of false memories depends strongly on the criterion, so fix criteria in advance in evaluating characters too.

### [B11] Szojka, Z. A., Block, S. & La Rooy, D. (2025) Is It Time to Leave the Shopping Mall Behind? [criticism]
- Venue and status: Applied Cognitive Psychology 39, e70083 (commentary)
- URL: https://gala.gre.ac.uk/id/eprint/50722/8/50722%20SZOJKA_Is_It_Time_To_Leave_The_Shopping_Mall_Behind_Measurement_Flaws_Plausibility_And_External_Validity_%28OA%29_2025.pdf
- Checked: body
- Main results: presents a reanalysis of B10's data (Andrews & Brewin 2024): people judged to have a false memory recalled on average 1.47 of 6 core items, 14% themselves said they remembered (35% by the researchers' judgment), and 4% under a strict criterion. Agreement between raters κ=0.49.
- Limits and contrary evidence: the numbers are a secondary citation of the reanalysis; the original by Andrews & Brewin was not read.
- Implication for this plan: the same data becomes 35% or 4%. When an LLM judge decides that something "changed", always report κ and sensitivity to the criterion as well.

### [B12] Conway, M. A. & Pleydell-Pearce, C. W. (2000) The construction of autobiographical memories in the self-memory system
- Venue and status: Psychological Review 107(2), 261–288 (peer reviewed)
- URL: https://research-information.bris.ac.uk/en/publications/the-construction-of-autobiographical-memories-in-the-self-memory-/
- Checked: bibliographic record only (abstract and content unconfirmed)
- Main results: (provisional) autobiographical memory is constructed each time from current goals (the working self) and the autobiographical knowledge base.
- Limits and contrary evidence: (interpretation) high descriptive power, but weak quantitative predictions that are hard to refute.
- Implication for this plan: the causal path "goals select what is recalled" can be verified directly by swapping only the goal and measuring the change in the set recalled.

## Prospective memory and metacognition

### [B13] Anderson, F. T. & McDaniel, M. A. (2019) Retrieval in prospective memory: Multiple processes or just delay?
- Venue and status: Quarterly Journal of Experimental Psychology 72(9), 2197–2207 (peer reviewed)
- URL: https://profiles.wustl.edu/en/publications/retrieval-in-prospective-memory-multiple-processes-or-just-delay/
- Checked: abstract only
- Main results: performance is higher with focal cues (which come into view naturally in processing the ongoing task) than with non-focal cues. Even a non-focal task with faster accumulation of information did not reach the focal condition, which supports the multiprocess view over the single-process delay theory.
- Limits and contrary evidence: research from the side of those who proposed the multiprocess view. Originals from the delay theory side were not read.
- Implication for this plan: always putting plans in the prompt makes the phenomenon of "forgetting" disappear, so separate it from a condition that recalls only when the cue appears in the scene.

### [B14] Uttl, B. (2011) Transparent Meta-Analysis: Does Aging Spare Prospective Memory with Focal vs. Non-Focal Cues? [counterevidence]
- Venue and status: PLOS ONE (peer reviewed, meta-analysis)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3033399
- Checked: body
- Main results: age-related decline is almost the same, focal d=−0.69 [−0.89, −0.50] and non-focal d=−0.64 [−0.78, −0.51]. However, these are illustrative values that include confounds. In proper tasks without confounds, focal d=−1.09 [−1.36, −0.85] and non-focal d=−0.86 [−1.15, −0.51]. This goes against the claim that "focal cues spare it from aging".
- Limits and contrary evidence: cross-sectional studies only. There are only 4 contrasts for proper non-focal tasks without confounds. The issue is **age differences**, not a denial of the main effect of focality itself.
- Implication for this plan: focality can be used as a task condition, but do not assume an interaction with individual differences (such as age).

### [B15] Rahnev, D. (2025) A comprehensive assessment of current methods for measuring metacognition
- Venue and status: Nature Communications 16, 701 (peer reviewed)
- URL: https://rahnevlab.gatech.edu/documents/papers/Rahnev_2025.pdf
- Checked: body (except part of the end)
- Main results: compares 17 measures. Split-half reliability averaged r=0.424 with 50 trials, 0.861 with 100 and 0.965 with 400. Retest reliability, on the other hand, was low for many; the ICC of M-Ratio was 0.16 with 50 trials and 0.42 even with 400. Confidence itself was above 0.86.
- Limits and contrary evidence: the retest is 1 dataset (6 days). Mostly perceptual tasks, so generalization to autobiographical or social judgment is unknown.
- Implication for this plan: what is stable in split halves is not stable across days. **To claim individual differences, an ICC between independent sessions of the same character is mandatory**, and 100 trials is only a guide to stability within one day. Decide the number needed from the pilot's ICC.

## Deliberation and belief updating

### [B16] Lieder, F. & Griffiths, T. L. (2020) Resource-rational analysis
- Venue and status: Behavioral and Brain Sciences (peer reviewed, with open commentary)
- URL: https://pubmed.ncbi.nlm.nih.gov/30714890/
- Checked: unconfirmed (fetch limit)
- Main results: (provisional) a methodology that derives cognitive mechanisms as optimal use of limited computational resources.
- Limits and contrary evidence: B17.
- Implication for this plan: use it as a proposal to decide the amount of deliberation by "size of stakes x uncertainty − computation cost", not as evidence of being human-like.

### [B17] Rahnev, D. (2020) Resource-rational analysis versus resource-rational humans [criticism]
- Venue and status: Behavioral and Brain Sciences, e19 (commentary)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7702215
- Checked: body
- Main results: criticizes that resource rationality is a methodological tool and not evidence that people are actually rational. The reasons are that the method is too flexible, experimental tasks are too simple, and the truly rational strategy cannot be computed.
- Limits and contrary evidence: a commentary with no new data.
- Implication for this plan: anything can be explained by adjusting the cost function afterwards, so freeze the cost parameters of deliberation before evaluation.

### [B18] Garrett, N. & Sharot, T. (2017) Optimistic update bias holds firm
- Venue and status: Consciousness and Cognition 50, 12–22 (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5380127
- Checked: body
- Main results: the amount of updating for negative events was 10.66 for good news and 6.62 for bad news (p<0.001). For positive events, 8.71 against 7.79 (p<0.01). It claims that asymmetric updating remains.
- Limits and contrary evidence: a rebuttal by those who proposed the bias. The difference for positive events is small. B19 concludes the exact opposite.
- Implication for this plan: the size of the asymmetry varies greatly with the kind of event and cannot be built in as a universal constant.

### [B19] Burton, J. W. et al. (2022) Optimism where there is none: asymmetric belief updating observed with valence-neutral life events [criticism]
- Venue and status: appears to be peer reviewed (journal to be confirmed)
- URL: https://discovery-pp.ucl.ac.uk/id/eprint/10136229
- Checked: unconfirmed (title only)
- Main results: according to the title, the same asymmetry is observed with events of neutral valence. If this is right, a statistical artifact of the updating method is strongly suspected.
- Limits and contrary evidence: B18. The original of Shah et al. (2016) was not read either.
- Implication for this plan: do not make optimism bias a default parameter, and if it is measured, always include a control with neutral events.

## Emotion and mood

### [B20] Moors, A., Ellsworth, P. C., Scherer, K. R. & Frijda, N. H. (2013) Appraisal Theories of Emotion: State of the Art and Future Development
- Venue and status: peer-reviewed review (appears to be Emotion Review; to be confirmed)
- URL: https://archive-ouverte.unige.ch/unige:97856
- Checked: unconfirmed (fetch limit)
- Main results: (provisional) emotion is a process arising from appraisals such as relevance to goals and ability to cope. Even for the same event, a different appraisal changes the emotion.
- Limits and contrary evidence: constructionism (B21) can regard appraisals not as causes but as descriptions of emotional experience.
- Implication for this plan: "event x goal → appraisal → action tendency" is a strong candidate path by which individual differences reach behavior, and can be tried with an ablation that removes only the appraisal variables.

### [B21] Russell, J. A. (2003) Core affect and the psychological construction of emotion [constructionism]
- Venue and status: Psychological Review (peer reviewed)
- URL: https://pubmed.ncbi.nlm.nih.gov/12529060/
- Checked: unconfirmed (bot check screen)
- Main results: (provisional) takes core affect, made of the 2 dimensions pleasant-unpleasant and arousal, as the basis, and discrete emotions as constructed.
- Limits and contrary evidence: opposed to appraisal theory and basic emotion theory. With 2 dimensions it is hard to separate states with different action tendencies, such as anger and fear.
- Implication for this plan: make a 2-dimensional state and a state of individual appraisals each other's controls, and compare them by how well they predict choices.

### [B22] Beedie, C., Terry, P. & Lane, A. (2005) Distinctions between emotion and mood
- Venue and status: Cognition & Emotion (peer reviewed)
- URL: https://research.aber.ac.uk/en/publications/distinctions-between-emotion-and-mood/
- Checked: unconfirmed
- Main results: (provisional) a study comparing the distinction between mood and emotion in ordinary people's explanations and in the academic literature.
- Limits and contrary evidence: people talking about them as different is not evidence that the mechanisms are different.
- Implication for this plan: define mood operationally as "a state without an object that decays slowly" and emotion as "a short response with an object", and do not write this as a fact about people.

### [B23] Dejonckheere, E. et al. (2019) Complex affect dynamics add limited information to the prediction of psychological well-being [close to a null result]
- Venue and status: Nature Human Behaviour 3(5), 478–491 (peer reviewed)
- URL: https://research.tilburguniversity.edu/en/publications/complex-affect-dynamics-add-limited-information-to-the-prediction-2/
- Checked: abstract only
- Main results: time series from 15 studies and 1,777 people. Measures of affect dynamics overlap strongly with each other, and add almost nothing to the prediction of life satisfaction, depression and borderline symptoms beyond average pleasant and unpleasant affect and variability.
- Limits and contrary evidence: the outcomes are well-being and symptoms, not choice of action. The original on inertia, Kuppens, Allen & Sheeber (2010) (https://pmc.ncbi.nlm.nih.gov/articles/PMC2901421 ), is unconfirmed.
- Implication for this plan: **put an "average level only" control before any parameter for emotional inertia**. If dynamics do not beat it, drop them.

### [B24] Ferrer, R. A. et al. (2020) The role of incidental affective states in appetitive risk behavior: A meta-analysis
- Venue and status: Health Psychology 39(12), 1109–1124 (peer reviewed, meta-analysis)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC8406737
- Checked: body (except part of the end)
- Main results: 91 experiments, 271 effect sizes. Unrelated negative emotion increases behavior such as smoking and drinking (d=0.29 [0.13, 0.45]). Limited to manipulations of mood, d=0.30 [0.04, 0.57]. **The effect on intention is d=0.06 and not significant**. The effect of positive emotion on behavior is d=0.08 and not significant.
- Limits and contrary evidence: limited to appetitive risk behavior. By design it cannot draw conclusions comparing discrete emotions.
- Implication for this plan: the effect of state is small, and it sometimes shows not in "what one says (intention)" but in "what one does". This supports making choice, not self-report, the main metric.

## Identity, attachment, trust, social influence and change

### [B25] McAdams, D. P. & McLean, K. C. (2013) Narrative Identity
- Venue and status: Current Directions in Psychological Science 22(3), 233–238 (peer-reviewed review)
- URL: https://journals.sagepub.com/doi/abs/10.1177/0963721413475622
- Checked: abstract only
- Main results: an internal life story that joins a reconstructed past and an imagined future. Narratives that find redemption in suffering, and narratives of agency, are related to mental health and maturity.
- Limits and contrary evidence: the relation is mainly correlational, and the authors themselves leave explaining causation to the future.
- Implication for this plan: coherence of the story is "how well it is told", not evidence of behavioral change, so separate evaluation of the reflection text from evaluation of later choices.

### [B26] Fraley, R. C. et al. (2021) Do life events lead to enduring changes in adult attachment styles? A naturalistic longitudinal investigation
- Venue and status: peer-reviewed longitudinal study (journal to be confirmed)
- URL: https://pubmed.ncbi.nlm.nih.gov/32790474/
- Checked: unconfirmed (bot check screen after the fetch limit)
- Main results: no numbers, because unconfirmed. The question is whether life events move attachment style only temporarily or change it lastingly.
- Limits and contrary evidence: the meta-analysis of stability, Fraley (2002), is also unconfirmed because the page opened was empty.
- Implication for this plan: measure change separately as "the shift just after" and "the shift left after returning". **The one paper to reread first**.

### [B27] Bühler, J. L. et al. (2024) Life events and personality change: A systematic review and meta-analysis
- Venue and status: European Journal of Personality 38(3), 544–568 (peer reviewed, preregistered meta-analysis)
- URL: https://boris.unibe.ch/185539
- Checked: abstract only
- Main results: 44 studies, 89 samples, 121,187 people. Personality change due to events is real but rather small. It is larger and more consistent in the work domain than in love.
- Limits and contrary evidence: states that the mechanism of change is not explained. Mainly observational studies, so selection effects are hard to exclude.
- Implication for this plan: **a design in which one event changes personality greatly goes against human data**. Use two layers, with traits moving little and policies of action and beliefs about relationships moving fast.

### [B28] Mayer, R. C., Davis, J. H. & Schoorman, F. D. (1995) An Integrative Model of Organizational Trust
- Venue and status: Academy of Management Review (peer reviewed, theory)
- URL: https://verdi.cs.ucl.ac.uk/constructDB/publications/mayer-integrative-1995.html
- Checked: unconfirmed
- Main results: (provisional) trust arises from the other party's ability, benevolence and integrity and from the truster's propensity, and leads to behavior that takes on risk.
- Limits and contrary evidence: the meta-analysis testing it, Colquitt et al. (2007) (https://pubmed.ncbi.nlm.nih.gov/17638454/ ), is also unconfirmed. Generalization beyond organizational settings is unknown.
- Implication for this plan: if trust is not 1 scalar but 3 components, ability, benevolence and integrity, choices should differ in "what to entrust to a competent but dishonest party", which is easy to refute.

### [B29] Franzen, A. & Mader, S. (2023) The power of social influence: A replication and extension of the Asch experiment
- Venue and status: PLOS ONE (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC10686423/
- Checked: unconfirmed (fetch limit; tried 2 times)
- Main results: a replication and extension of Asch's conformity experiment. The error rate and the relation to personality are not given because they are unconfirmed.
- Limits and contrary evidence: unconfirmed.
- Implication for this plan: conformity is an example of a strong situation. In scenes that measure individual differences, manipulate the strength of the situation and include conditions where the difference disappears.

### [B30] Murdoch, E. M. et al. (2023) The effectiveness of self-distanced versus self-immersed reflections among adults
- Venue and status: Stress and Health 39(2), 255–271 (peer reviewed, preregistered meta-analysis)
- URL: https://researchers.mq.edu.au/en/publications/the-effectiveness-of-self-distanced-versus-self-immersed-reflecti/
- Checked: abstract only
- Main results: 25 experiments, N=2,397. Distanced reflection is better than immersed reflection, but only slightly (g=0.19 [0.05, 0.33]).
- Limits and contrary evidence: the authors state that the quality of the evidence is uncertain or at risk of bias. Not evidence of lasting behavioral change.
- Implication for this plan: the effect of the "form" of reflection is small even in people. Manipulate not only the form but whether events are referred to.

### [B31] Dang, J., King, K. M. & Inzlicht, M. (2020) Why Are Self-Report and Behavioral Measures Weakly Correlated? [central to the plan]
- Venue and status: Trends in Cognitive Sciences 24(4), 267–269 (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7977810
- Checked: body
- Main results: for self-control, empathy, risk preference and others, the average correlation between self-report and behavioral measures of the same construct is about 0 to 0.20. The causes are the low reliability of behavioral tasks for individual differences and differences in the response processes measured.
- Limits and contrary evidence: a short essay with no new data.
- Implication for this plan: **even in people, questionnaire personality and choice of action hardly agree**. If the two agree highly in an LLM, suspect repetition of the prompt rather than being human-like.

## Cognitive architectures

### [B32] Laird, J. E. (2022) An Analysis and Comparison of ACT-R and Soar
- Venue and status: arXiv:2201.09305 (appears to be included in Advances in Cognitive Systems 2021 too)
- URL: https://arxiv.org/abs/2201.09305v1
- Checked: unconfirmed (fetch limit)
- Main results: (provisional) ACT-R emphasizes quantitative fits to human data such as response time and accuracy, and Soar emphasizes implementing the functions of general intelligence.
- Limits and contrary evidence: a comparison by the developer of Soar.
- Implication for this plan: adopt neither as a whole; compare only base-level activation (recency x frequency) and deliberation at an impasse as components.

### [B33] Laird, J. E. (2022) Introduction to the Soar Cognitive Architecture
- Venue and status: arXiv:2205.03854 (preprint)
- URL: https://arxiv.org/abs/2205.03854v1
- Checked: abstract only
- Main results: an overview of Soar 9.6. It covers decision making, impasses and substates, chunking, reinforcement learning, semantic and episodic memory, and spatial-visual reasoning.
- Limits and contrary evidence: an overview by the developer, not a test of human individual differences.
- Implication for this plan: the rule "move to deliberation only when knowledge does not decide" can be tried as it is as a trigger for deliberation.

### [B34] Licenses of ACT-R and Soar
- Venue and status: sites (GitHub)
- URL: https://github.com/asmaloney/ACT-R (a third-party mirror of ACT-R 7) · https://github.com/SoarGroup/Soar (official)
- Checked: body
- Main results: ACT-R is LGPL 2.1 and Soar is BSD 2-Clause.
- Limits and contrary evidence: ACT-R was checked on a mirror, not the official site. Check the official statement before distributing.
- Implication for this plan: if code is incorporated, Soar's terms are more permissive. If only the activation formula is implemented ourselves, neither code is needed.

## Open questions

### Question 1: do individual differences come from state and motivation, or are they just a paraphrase of the persona text?
- H1a: explicit goals and appraisal states change choices. H1b: a fixed persona + memory gives the same difference.
- Falsifiable prediction: under H1a, if persona text and memory are kept the same and only the state is swapped, choices swap to follow the state. If they do not change, or change as much with the same amount of unrelated text, reject H1a.
- Data that would tell: a state-swap experiment, a shuffled-state control, and ICC between independent sessions (B15, B31).

### Question 2: are the dynamics of emotion (inertia) necessary, or is the average level enough?
- H2a: carry-over and decay have predictive power of their own for later choices. H2b: the mean and the size of variation are enough (by analogy with B23).
- Falsifiable prediction: under H2a, choices change with sequences of events that have the same mean and differ only in order. If it does not beat a mean-only model on unused data, reject H2a.
- Data that would tell: sequences of the same set of events in different orders, and manipulation of time intervals.

### Question 3: is recall spreading activation or compound-cue matching?
- H3a: there is indirect recall that travels through a network of concepts (B07). H3b: direct matching with the current cue is enough (B08).
- Falsifiable prediction: under H3a, events with low direct similarity to the current situation that are linked only by a 2-step relation affect choices. If the effect disappears when direct similarity is controlled, H3b.
- Data that would tell: a memory set in which direct similarity and distance of relation are manipulated independently.

### Question 4: does reflection produce change based on events, or only make up plausible stories?
- H4a: reflection that cites events updates beliefs and changes later choices. H4b: reflection changes only the narration (causation unexplained in B25, small effect in B30).
- Falsifiable prediction: under H4a, replacing events with counterfactual ones changes the direction of change too, and unrelated events do not change it. If it changes in the same direction even after replacement, H4b.
- Data that would tell: in 4 conditions, true events / replaced events / reflection without events / no reflection, a judge who does not see the reflection text scores later choices.

### Question 5: does change last, or return to baseline?
- H5a: a single event changes it lastingly. H5b: it moves just after and most of it returns, leaving a small change (consistent with the small effect in B27).
- Falsifiable prediction: under H5b, the difference just after shrinks when time and unrelated events are placed in between. If the long-term difference equals the one just after, reject H5b (also examine the possibility of an implementation artifact in LLMs, where the record stays).
- Data that would tell: repeated measurement just after, medium term and long term, and a condition with the record of change removed from the prompt.

### Question 6: is asymmetry in belief updating due to motivation or an artifact of measurement?
- H6a: desirable information is taken in more strongly (B18). H6b: an artifact of the probability scale and the procedure (B19, only the title checked).
- Falsifiable prediction: under H6b, the same asymmetry appears for events of neutral valence. If the direction does not change when desirability is reversed, reject H6a.
- Data that would tell: an updating task in which the amount of information is matched and only desirability (positive, negative, neutral) is manipulated, and the difference from Bayesian updating.

## List of unconfirmed and missing items
- Items whose page could not be opened or for which nothing but the record could be read: B02, B03, B07, B12, B16, B19, B20, B21, B22, B26, B28, B29, B32.
- Mentioned in the text but not read: Kuppens et al. (2010), Fraley (2002), Colquitt et al. (2007), Shah et al. (2016), Andrews & Brewin (2024).
- Missing: the original on procedural memory, the original of McDaniel & Einstein's multiprocess view, the original from the delay theory side, and the incremental validity of narrative identity in Adler et al. (2016).
- The main cause is the shared WebFetch limit (100 per hour). Order of priority when resuming: B26 (by a route other than PubMed) → B29 → B19 → Kuppens (2010) → Colquitt (2007) → B32.
