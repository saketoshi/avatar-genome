# A. Human personality, values, motivation, exploration and rest (R0 literature map)

Survey date 2026-12-26. All numbers come from pages that were actually opened. The pages were read through a summarizing model, so check the numbers against the originals before citing them in a paper. "Body" means that the public full text was opened; for long papers the end was not read (stated in the relevant items). Items that could not be opened because the fetch limit was reached are marked "Unconfirmed" and have no numbers.
Human effect sizes are treated as a guide for comparison, not as expected values for LLM agents.

## Traits, states and behavior

### [A01] Fleeson & Gallagher (2009) Big Five standing and the distribution of trait expression in behavior (synthesis of 15 experience-sampling studies)
- Venue and status: Journal of Personality and Social Psychology 97(6), 1097-1114 (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC2791901
- Checked: body (end not read)
- Main results: 495 people, 21,871 reports. The correlation between questionnaire traits and the "average state" was r = .42 (extraversion) to .56 (intellect). For a randomly chosen single state it was r = .18 to .37. The within-person share of variance was 78% for extraversion, 75% for conscientiousness, 63% for agreeableness, 62% for emotional stability and 49% for intellect.
- Limits and contrary evidence: "behavior" is the person's self-report of their state, not an observed choice. Mainly university students. Short periods.
- Implication for this plan: do not judge individual differences from one choice; repeat over many scenes and compare both the mean and the distribution. Large within-person variance is not in itself a failure.

### [A02] Mischel & Shoda (1995) A cognitive-affective system theory of personality
- Venue and status: Psychological Review (peer reviewed)
- URL: https://pubmed.ncbi.nlm.nih.gov/7740090/
- Checked: unconfirmed (the page was opened but showed neither the record nor the abstract; the PDF could not be obtained either)
- Main results: no numbers, because unconfirmed. It is generally cited as a theory that individual differences appear not only in means but in patterns of "in this situation, do this" (if-then).
- Limits and contrary evidence: how stable if-then patterns are, and whether they replicate, was not verified in this survey.
- Implication for this plan: a candidate ground for adding an "individual x situation" interaction to the main metrics, but the original must be checked before citing it.

### [A03] Soto (2019) How replicable are links between personality traits and consequential life outcomes?
- Venue and status: Psychological Science 30(5) (peer reviewed)
- URL: https://www.psychologicalscience.org/journals/psychological-science/0956797619831612/
- Checked: abstract only
- Main results: preregistered replication of 78 associations (median sample N = 1,504). 87% were significant in the expected direction. Effects were about 77% of the original size.
- Limits and contrary evidence: the target is life outcomes, not choices made on the spot. The original effects were overestimated.
- Implication for this plan: traits do have predictive power, but compute statistical power with the effect sizes of earlier studies discounted.

### [A04] Dang, King & Inzlicht (2020) Why are self-report and behavioral measures weakly correlated?
- Venue and status: Trends in Cognitive Sciences 24(4), 267-269 (peer reviewed, short essay)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7977810
- Checked: body
- Main results: the average correlation between self-report and behavioral measures of the same construct is 0 to 0.20 (self-control, emotional intelligence, empathy, risk preference, creativity).
- Limits and contrary evidence: an essay that attributes this to the low reliability of behavioral tasks and to different response processes. No new data.
- Implication for this plan: an agent answering a questionnaire in line with its personality is not taken as evidence of individual differences in behavior.

### [A05] Frey, Pedroni, Mata, Rieskamp & Hertwig (2017) Risk preference shares the psychometric structure of major psychological traits
- Venue and status: Science Advances 3(10), e1701381 (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5627985
- Checked: body (end not read)
- Main results: N = 1,507, 39 measures. The correlation between self-report and behavioral measures averaged 0.06. The 6-month retest (n = 109) was 0.68 for self-report, 0.46 for behavioral measures and 0.85 for the general factor R.
- Limits and contrary evidence: the risk domain only. The low reliability of behavioral tasks lowers the correlations.
- Implication for this plan: measure retest reliability of each behavioral task first, and remove tasks with low reliability from the main metrics of individual differences.

## Scales and dimensions

### [A06] Kajonius & Johnson (2019) Assessing the structure of the public-domain IPIP-NEO-120
- Venue and status: Europe's Journal of Psychology (peer reviewed, CC BY 4.0)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7871748
- Checked: body
- Main results: N = 320,128 (US volunteers, mean age 28.1). Mean α of the facets = .78, with 4 of the 30 below .70. The fit of the second-order factor model is "acceptable at best" (many RMSEA > .05, CFI/TLI < .90).
- Limits and contrary evidence: not a representative sample. Modesty is almost detached from agreeableness, and some openness facets have weak loadings. The original, Johnson (2014), was not opened.
- Implication for this plan: mainly use the 5 domains, and do not claim to have manipulated the 30 facets separately.

### [A07] International Personality Item Pool permission page
- Venue and status: official site
- URL: https://ipip.ori.org/newPermission.htm
- Checked: body
- Main results: states that items and scales are in the public domain, that anyone may use them commercially or not, and that no request for permission is needed.
- Limits and contrary evidence: the rights to translated versions are unclear from what was checked on this page. Because the items are public, they may be in LLM training data (a guess).
- Implication for this plan: IPIP-NEO-120 can be bundled in a public repository, but to avoid contamination from training data, use reworded items and behavioral tasks alongside.

### [A08] Lee & Ashton HEXACO-PI-R official site
- Venue and status: official site (© 2009 Kibeom Lee & Michael C. Ashton)
- URL: https://hexaco.org/hexaco-inventory
- Checked: body
- Main results: free only for non-profit academic research. Others must contact the authors. Public online surveys and apps are not allowed unless password protected or not discoverable by search.
- Limits and contrary evidence: not in the public domain. We could not confirm a statement on whether items may be put in a public repository.
- Implication for this plan: do not bundle HEXACO item text. If honesty-humility is needed, consider an alternative scale from IPIP.

### [A09] Zettler, Thielmann, Hilbig & Moshagen (2020) The nomological net of the HEXACO model
- Venue and status: Perspectives on Psychological Science 15(3) (peer reviewed)
- URL: https://www.psychologicalscience.org/journals/perspectives/1745691619895036/
- Checked: abstract only
- Main results: 426 meta-analyses, 436 samples, 3,893 effect sizes. Each dimension corresponds to one domain (honesty-humility = exploitation, emotionality = insecurity, extraversion = sociality, agreeableness = obstruction, conscientiousness = duty, openness = exploration).
- Limits and contrary evidence: the authors are themselves part of HEXACO research. The abstract has no individual effect sizes, and values for behavioral measures alone are unconfirmed.
- Implication for this plan: decide in advance, for each trait, "scenes where a difference should appear" and "scenes where it should not", so that discriminant validity can be tested.

### [A10] Thielmann, Spadaro & Balliet (2020) Personality and prosocial behavior: a theoretical framework and meta-analysis
- Venue and status: Psychological Bulletin (DOI 10.1037/bul0000217, peer reviewed)
- URL: https://zenodo.org/record/3731374
- Checked: abstract only (the PDF could not be read)
- Main results: 770 studies, 3,523 effects, 6 kinds of economic game, 8 broad traits and 43 narrow traits. Many of the traits involved in prosocial behavior operate in situations that offer "an opportunity to exploit".
- Limits and contrary evidence: correlation values per trait are unconfirmed.
- Implication for this plan: personality differences appear only when the situation allows, so always build incentives related to personality (exploitation, retaliation and so on) into the options.

### [A11] DeYoung (2015) Cybernetic Big Five Theory (CB5T)
- Venue and status: Journal of Research in Personality 56, 33-58 (peer reviewed, theory)
- URL: https://experts.umn.edu/en/publications/cybernetic-big-five-theory/
- Checked: abstract only
- Main results: divides individual differences into "traits" (parameters of goal-pursuit mechanisms) and "characteristic adaptations" (goals, interpretations and strategies shaped by circumstances). No effect sizes are reported.
- Limits and contrary evidence: an integrating theory; this does not mean each mapping to a mechanism has been verified.
- Implication for this plan: the most direct theoretical ground for a design that keeps slow parameters (traits) and goals, interpretations and strategies that change with events (adaptations) in separate variables.

## Stability and change

### [A12] Bleidorn, Schwaba, Zheng, Hopwood, Sosa, Roberts & Briley (2022) Personality stability and change: a meta-analysis of longitudinal studies
- Venue and status: Psychological Bulletin 148(7-8), 588-619 (peer reviewed)
- URL: https://pesquisa.bvsalud.org/ses/resource/pt/mdl-35834197 (abstract), https://www.gwern.net/doc/psychology/personality/2022-bleidorn.pdf (body)
- Checked: body (end not read)
- Main results: rank-order stability, 189 studies, N = 178,503; mean-level change, 276 studies, N = 242,542. Rank-order stability of self-report r = .608 [.579, .637]. It levels off at about age 25, and the increase from 25 to 60 is about .035. Cumulative change over life is about 1.5 SD for emotional stability and about 1 SD for conscientiousness (approximate).
- Limits and contrary evidence: biased toward the West, with little on old age. Moderators explain about 50% of heterogeneity for stability and about 5% for mean-level change. Narrow facets are less stable than broad domains.
- Implication for this plan: human trait change happens over years, so an agent whose trait values move a lot after a few dozen events is judged to be drifting, not "growing like a human".

### [A13] Bühler, Orth, Bleidorn, Weber, Kretzschmar, Scheling & Hopwood (2024) Life events and personality change: a systematic review and meta-analysis
- Venue and status: European Journal of Personality (peer reviewed, preregistered)
- URL: https://boris.unibe.ch/185539/1/B_hler_et_al_2023_EJP.pdf
- Checked: body (end not read)
- Main results: 44 studies, 89 samples, 519 effect sizes, 121,187 people. The absolute standardized mean change was about 0.00-0.34 in the love domain and 0.01-0.28 in the work domain. Examples: first job → conscientiousness 0.276 (but N = 612), marriage → openness -0.175. The largest, 0.337, is life satisfaction, not a personality trait. No significant individual effect of bereavement.
- Limits and contrary evidence: only 33% have a comparison group. 96% are Western and all are self-report. Egger's test is significant (p = .003) and heterogeneity is large.
- Implication for this plan: to show change caused by events, a control group without events is mandatory, and the expected trait change is set small.

### [A14] Haehner, Krämer, Wright & Bleidorn (2025) Life events and changes in personality traits: a coordinated data analysis
- Venue and status: European Journal of Personality (peer reviewed; shown as advance publication when checked)
- URL: https://www.diw.de/de/diw_01.c.975166.de/s_15673.html
- Checked: abstract only
- Main results: 7 large panels, N = 196,256. Big Five change with events is small, averaging b_std = 0.05. Consistent findings are employment → higher conscientiousness and emotional stability, and marriage → lower openness.
- Limits and contrary evidence: the change is about the same as for self-esteem and smaller than for life satisfaction.
- Implication for this plan: even with newer and larger evidence than A13, the effect is small. The main metric of change is placed not on trait values but on goals, beliefs and strategies related to the event.

### [A15] Küchler, Borgdorf, Aguilar-Raab & Wrzus (2025) Effects of reflective processes on the development of adults' social and emotional traits: two multi-method studies
- Venue and status: Journal of Personality 94(1), 60-80 (peer reviewed, doi:10.1111/jopy.13016)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC12780306/
- Checked: body (end not read)
- Main results: in study 1 (2 time points 6 months apart, 615 people → 309 people), the frequency of comparison with one's past self predicted a rise in self-reported emotional stability (b = .055, p = .010), and comparison with others did so too (b = .048, p = .023). There was no effect on extraversion or on implicit measures. In study 2 (experiment, 231 people), self-reported emotional stability (b = .057) and extraversion (b = .047) rose, but implicit emotional stability fell, contrary to the hypothesis (b = -.041, p = .046), and implicit extraversion did not change.
- Limits and contrary evidence: study 1 is correlational with large dropout (73% in the US). In study 2 both groups went through the same stress and interpersonal procedures, so the effect of reflection alone cannot be separated. The manipulation check also showed no group difference in reported comparison.
- Implication for this plan: even in people, the frequency of comparison was related only weakly, and only to questionnaire values. The effect of reflection alone is not separated, and behavior was not measured. For agents, include "a group that went through the same events without reflection", and judge by change in behavior rather than self-description.

## Values and behavior

### [A16] Bardi & Schwartz (2003) Values and behavior: strength and structure of relations
- Venue and status: Personality and Social Psychology Bulletin 29(10), 1207-1220 (peer reviewed)
- URL: https://cris.huji.ac.il/en/publications/values-and-behavior-strength-and-structure-of-relations/
- Checked: abstract only
- Main results: 3 studies. The relation to behavior is strong for stimulation and tradition, medium for hedonism, power, universalism and self-direction, and slight for security, conformity, achievement and benevolence. It suggests that normative pressure hides the relation.
- Limits and contrary evidence: the abstract has no correlation values. The subject is behavior repeated in daily life.
- Implication for this plan: the effect of values is not uniform, so use stimulation and tradition, where differences appear easily, as positive controls, and benevolence and security as hard conditions.

### [A17] Lee, Bardi, Gerrans, Sneddon, van Herk, Evers & Schwartz (2022) Are value-behavior relations stronger than previously thought?
- Venue and status: European Journal of Personality 36(2), 133-148 (peer reviewed)
- URL: https://journals.sagepub.com/doi/full/10.1177/08902070211002965
- Checked: body (end not read)
- Main results: part 1 analyzed 5,348 people; values and behavior correlated at r = .136-.551. For universalism toward animals, the quantile correlation went from .334 at the 10th percentile to .738 at the 90th. For spending, which is strongly constrained, r = .088-.090, and .172-.187 even at the 90th percentile.
- Limits and contrary evidence: Australia only. The high correlations are for "behavior chosen to express the value"; they are small for spending.
- Implication for this plan: the effect of a value is large when the value is important to the person and when situational constraints are weak. Expect no difference in people with moderate values.

### [A18] Skimina, Cieciuch, Schwartz, Davidov & Algesheimer (2019) Behavioral signatures of values in everyday behavior
- Venue and status: Frontiers in Psychology 10, 281 (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC6401649
- Checked: body (study 2 not read)
- Main results: study 1 (N = 703). Most correlations with single behaviors are weak. Aggregating the 10 strongest behaviors gives .25-.45, mean .32. Of 19 values, 4 have a clear signature, 6 a weak one and 9 none.
- Limits and contrary evidence: the values are computed after choosing the top 10 behaviors, so they tend to be overestimated. Biased toward young people, and self-report.
- Implication for this plan: even if all 19 values are put in, half may be impossible to identify from behavior, so narrow to a few values.

(We did not find in this search a large meta-analysis dealing only with the relation between values and behavior. This does not mean that none exists.)

## Need satisfaction

### [A19] Chen, Vansteenkiste et al. (2015) Satisfaction, frustration and strength of basic psychological needs across four cultures (BPNSFS)
- Venue and status: Motivation and Emotion 39(2), 216-236 (peer reviewed)
- URL: https://acuresearchbank.acu.edu.au/item/87q62/basic-psychological-need-satisfaction-need-frustration-and-need-strength-across-four-cultures
- Checked: abstract only
- Main results: study 1 N = 685 (Belgium, China), study 2 N = 1,051 (Belgium, China, US, Peru). Satisfaction of each of the 3 needs, autonomy, competence and relatedness, uniquely predicted well-being.
- Limits and contrary evidence: what is predicted is well-being, not choice of action. Biased toward young people. For criticism of the measure see A20. Terms of use of the scale are unconfirmed.
- Implication for this plan: self-determination theory supports "one feels better when needs are satisfied", but is not direct support for "need variables change choices".

### [A20] Murphy, Watts, Baker, Don, Jolink & Algoe (2023) The BPNSFS probably do not validly measure need frustration
- Venue and status: Psychological Assessment 35(2), 127-139 (peer reviewed, published in advance in 2022; volume and pages as shown in search results)
- URL: https://read.qxmd.com/read/36442044/the-basic-psychological-need-satisfaction-and-frustration-scales-probably-do-not-validly-measure-need-frustration
- Checked: abstract only
- Main results: 8 samples. Concludes that satisfaction and frustration look like separate factors probably mainly because of a method artifact from the direction of the items (positive or negative).
- Limits and contrary evidence: the authors themselves limit the claim with "probably". Individual statistics are unconfirmed.
- Implication for this plan: do not make "satisfaction" and "frustration" 2 independent variables; start with 1 variable per need, and add more only when separating brings a benefit.

## Curiosity and exploration

### [A21] Wilson, Geana, White, Ludvig & Cohen (2014) Humans use directed and random exploration
- Venue and status: Journal of Experimental Psychology: General 143(6), 2074-2081 (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5635655
- Checked: body
- Main results: 30 people analyzed. With 6 choices left rather than 1, the information bonus increased (t(29) = 5.05, 25 of 30 people), and so did decision noise (F(1,119) = 65.97, 28 of 30 people).
- Limits and contrary evidence: students of one university only. In a supplementary experiment there was no difference between 6 and 11 choices. The source of the noise is unknown. Not a study of individual differences.
- Implication for this plan: raising an LLM's temperature increases only random exploration. Verify an implementation of curiosity by whether the information bonus differs between 1 and several choices left. Do not require it to keep increasing with the number.

### [A22] Anvari, Billinger, Analytis, Franco & Marchiori (2024) Convergent validity, domain generality and temporal stability of measures of the tendency to explore
- Venue and status: Nature Communications (peer reviewed)
- URL: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11375013/
- Checked: body (end not read)
- Main results: 678 people, 254 retested about 1 month later. Almost no convergent validity among behavioral measures (the only positive, significant correlations between tasks were r = .23 and .17). Self-report and behavior did not correlate either, apart from a few inconclusive cases. Retest was .44-.69 for behavior and .59-.77 for self-report (the upper limit differs between text and table).
- Limits and contrary evidence: the model of a "general tendency to explore" did not fit; it is stable within a task and does not generalize between tasks.
- Implication for this plan: if one curiosity variable drives exploration in every task, it is too consistent compared with people. Do not take a high correlation between tasks as evidence of being human-like.

### [A23] Witte, Thalmann & Schulz (2025) Model-based exploration is measurable across tasks but not linked to personality and psychiatric assessments
- Venue and status: Scientific Reports 15, 27479 (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC12304400/
- Checked: body (checked by the person in charge of verifying sources)
- Main results: 236 people, 175 after 6 weeks. Even for the same strategy, correlations between tasks are very small, in the same direction as A22. When the model was simplified, 2 factors appeared, value-guided exploration and directed exploration. No significant relation to self-reported exploration or mood.
- Limits and contrary evidence: the directed exploration factor was obtained only at the second session.
- Implication for this plan: do not make curiosity a single value. Keep the 2-factor view as a candidate too.

## Boredom, rest and opportunity cost

### [A24] Kurzban, Duckworth, Kable & Myers (2013) An opportunity cost model of subjective effort and task performance
- Venue and status: Behavioral and Brain Sciences 36(6) (peer reviewed, theory)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3856320
- Checked: body (end not read)
- Main results: treats the feeling of effort as a signal of the cost of not using the same cognitive processes for the best alternative. A drop in performance is reallocation, not depletion of a resource. It predicts that performance falls when there is an attractive alternative (for example, a smartphone), and that, depending on the tasks, performance on a second one may even rise.
- Limits and contrary evidence: the mathematical model is an illustration, and the authors themselves do not call it verified.
- Implication for this plan: have the agent choose rest and play by comparison with the value of alternative activities, not by a "stamina gauge" that runs down. The two can be told apart by manipulating the value of the alternative.

### [A25] Seiler, Dan, Tüscher, Loewenstein & Rumpel (2022) A task that induces and quantifies boredom (Boredom Choice Task)
- Venue and status: Scientific Reports (peer reviewed)
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC8873446
- Checked: body
- Main results: 4 experiments (49, 53, 40 and 148 people). People avoid monotonous options (median bias 0.12-0.30). The correlation with state boredom was R = .30 in the exploratory analysis and R = .32 in the replication (p = .02). AIC was 1451 for the full model, 1489 for information content only and 1679 for individual bias only.
- Limits and contrary evidence: mainly young students, and weaker online. Exploratory behavior itself was not measured, and the distinction between curiosity and boredom is an interpretation.
- Implication for this plan: boredom can be computed from the entropy of the recent sequence of experience, and so can be implemented and verified without relying on the LLM's self-report.

### [A26] Hagger, Chatzisarantis et al. (2016) A multilab preregistered replication of the ego-depletion effect
- Venue and status: Perspectives on Psychological Science 11(4), 546-573 (peer reviewed)
- URL: https://research-portal.uu.nl/en/publications/a-multilab-preregistered-replication-of-the-ego-depletion-effect/
- Checked: abstract only
- Main results: 23 laboratories, N = 2,141. The effect is d = 0.04, 95% CI [-0.07, 0.15], indistinguishable from zero.
- Limits and contrary evidence: a replication of a particular task procedure; it does not deny fatigue from long work in general. For the later multisite test see A27 (unconfirmed).
- Implication for this plan: do not make the assumption that self-control runs out like a resource a default mechanism.

### [A27] Vohs et al. (2021) A multisite preregistered paradigmatic test of the ego-depletion effect
- Venue and status: Psychological Science (peer reviewed)
- URL: https://experts.umn.edu/en/publications/a-multisite-preregistered-paradigmatic-test-of-the-ego-depletion-/
- Checked: unconfirmed (the PubMed abstract page was opened but showed no content)
- Main results: no numbers, because unconfirmed.
- Limits and contrary evidence: there is a commentary saying it "neither supports nor denies existence" (only the title was checked): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8134656/
- Implication for this plan: do not make the assumption that self-control runs out like a resource a default mechanism (A26 alone is enough to keep this decision).

## Open questions

### Question 1. Do individual differences appear in "means" or in "situation x individual patterns"?
- Hypothesis H1a (mean difference): trait values shift choice rates uniformly across all scenes. H1b (if-then pattern): differences concentrate in scenes with an incentive (A02, A10).
- Falsifiable prediction: if H1b is right, a model with an individual x situation interaction predicts choices in unused scenes better than main effects alone. If there is no improvement, reject H1b.
- Data that would tell: measure the same individual repeatedly in pairs of scenes in which the presence of a trait-relevant incentive is manipulated, and hold out by scene.

### Question 2. Does an explicit state really add anything to a condition with personality text only?
- Hypothesis H2a: adding need, value and state variables increases individual differences in behavior. H2b: only narration (self-report) increases and behavior does not change (in people too, self-report and behavior correlate at 0-.20, A04, A05).
- Falsifiable prediction: under H2a, the rate of identifying individuals from behavior and the retest reliability are higher than with personality text of the same information and length. If only differences in narration increase, H2b.
- Data that would tell: a text-only control matched for information, a control with state values swapped between individuals, and separate scoring of behavior logs and questionnaires.

### Question 3. Is curiosity one general trait or a strategy per task?
- Hypotheses H3a (general trait), H3b (task specific, A22).
- Falsifiable prediction: under H3a, the amount of exploration correlates clearly and positively across 3 or more kinds of task. Under H3b, it is stable within a task (.44-.69 in people) but almost 0 between tasks. If an agent's correlation between tasks is far above the human .17-.23, reject "human-like".
- Data that would tell: several exploration tasks including one with a limited number of choices left, a retest after an interval, and separate estimates of directed and random exploration.

### Question 4. Are rest and play about depletion of a resource or opportunity cost?
- Hypothesis H4a (depletion): rest increases with the amount of work alone. H4b (opportunity cost, A24): it is decided by the value of the alternative activity and of the current task.
- Falsifiable prediction: when the amount of work is fixed and only the appeal of the alternative is raised, H4b predicts more rest and play, and H4a no change. If there is no response to appeal, reject H4b.
- Data that would tell: a factorial design of amount of work x value of the alternative x monotony (sequence entropy).

### Question 5. Do events change traits or characteristic adaptations?
- Hypothesis H5a: events and reflection move trait values. H5b: what moves is mainly goals, beliefs and strategies, with traits almost unchanged (consistent with A11, A13, A14, A15).
- Falsifiable prediction: under H5b, change is limited to scenes related to the event, and choices on unrelated scenes and questionnaire traits do not differ from controls. If unrelated scenes move too, reject H5b and suspect general drift.
- Data that would tell: 3 groups with the event, without it and with a different event; with and without reflection; related and unrelated scenes; and a counterfactual rerun with the record of the event erased.

### Question 6. Do values always guide behavior, or only when important and weakly constrained?
- Hypothesis H6a: uniform and linear. H6b: strong when importance is high and constraints are weak (A16, A17).
- Falsifiable prediction: under H6b, the interaction of the importance of the value and situational constraint is significant, and the effect is largest with high importance and low constraint. If the effect is the same in every condition, reject H6b.
- Data that would tell: a set of persons with importance varied continuously, and choice scenes in which cost and normative pressure are manipulated.
