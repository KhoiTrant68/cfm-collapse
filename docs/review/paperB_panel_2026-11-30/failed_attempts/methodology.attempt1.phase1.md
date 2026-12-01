## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by me): from a methodology seat this asks whether the experimental design actually tests what is claimed, whether data handling and preprocessing are specified, whether statistical reporting (number of seeds or independent runs, interval estimates, the denominator behind every rate, threshold choices for any derived metric) meets the bar a careful ML referee would apply, and whether code, configurations, and checkpoints are described well enough that an independent group could rerun the central experiments.

D2 (domain_accuracy, mandatory, owned by the domain seat): whether the claims match current evidence in the field, whether prior work is represented fairly, and whether technical terminology and cited results are stated correctly. I do not score it, but where a methodological check depends on a domain fact (for example, which sampler or solver a cited baseline used) I will note the dependency in prose.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate but eligible for methodology): whether the central thesis is internally consistent and whether the evidence offered actually licenses it. From my seat, this is the bridge between formal statements and experiments: do the conditions under which any formal result is proved hold for the quantities that are actually measured, and do the experiments discriminate the stated mechanism from plausible alternatives rather than merely being compatible with it.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat): whether framing, definitions, and implications are reachable for readers in adjacent fields and whether interdisciplinary claims are substantiated. Not mine to score.

D5 (writing_and_structure, normal, owned by the editor): organisation, clarity, figures and tables, and conventions. Not mine to score, though unclear figure axes or undefined table columns that block statistical interpretation will be raised as methodology findings.

D6 (venue_fit_and_contribution, mandatory, owned by the editor): fit to the configured venue and originality or significance of the contribution. Not mine to score; no venue target has been bound for this panel.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: number of independent seeds or training runs per configuration; confidence intervals or bootstrap intervals on every headline rate and AUC; explicit denominators; sensitivity of headline percentages to detection thresholds and to the choice of similarity metric; whether predictions for intervention experiments were fixed before results were seen and could have come out otherwise; specification of solver, step counts, noise schedule, and hyperparameters sufficient for reproduction; availability of code and checkpoints.
what_triggers_block: a headline quantitative claim rests on a single run or a single threshold or metric choice with no interval and no sensitivity analysis, or an intervention experiment has no stated outcome that would have counted against the hypothesis.
what_triggers_warn: intervals, seed counts, or threshold sensitivity are reported for some but not all headline numbers, or reproduction details (solver settings, checkpoints, preprocessing) are incomplete but recoverable from text.
what_triggers_fatal: the central quantitative result is shown to be an artefact of the measurement pipeline itself (for example circular selection, test-set leakage, or a metric that guarantees the reported outcome regardless of the mechanism).

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: whether each formal result's hypotheses are verified, estimated, or at least checked for the exact quantities measured in the experiments; whether the experiments separate the proposed mechanism from rival explanations; whether qualitative wording in abstract and conclusions matches the strength of the quantitative evidence.
what_triggers_block: a formal result is invoked as explaining the experiments while its key hypothesis is neither verified nor estimated for the measured quantities, or a rival explanation that predicts the same observations is not addressed.
what_triggers_warn: hypotheses are checked only partially or on a subset of settings, or abstract and conclusion wording overstates what the experiments show without contradicting them.
what_triggers_fatal: the experimental evidence directly contradicts a hypothesis or prediction that the central thesis depends on, while the paper presents it as support.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
