## Contract Paraphrase

D1 (methodology_rigor): From a methodology seat, this asks whether the empirical design can actually answer the questions the work poses. I read it as covering the experimental design itself (what is manipulated, what is held fixed, what the comparison is), the handling of data and generated samples, the completeness of statistical reporting (seeds, number of runs, uncertainty intervals, effect sizes, threshold choices), and whether another group could reproduce the numbers from what is written. It is mandatory and owned by my seat.

D2 (domain_accuracy): This dimension concerns whether claims match the current state of evidence in the field, whether prior work is described faithfully, and whether domain terms and known results are used correctly. It is owned by the domain seat; I do not score it, although methodological problems I find may bear on it.

D3 (argumentative_coherence): For my seat this means checking that the chain from assumptions, to formal statements, to measured quantities, to conclusions holds together: the hypotheses of any formal result must be the ones verified empirically, the evidence must support the strength of the stated claims, and there must be no inferential fallacy (for example treating correlation as mechanism, or reading confirmation into a test that could not fail). It is mandatory; the devil's advocate owns it and I am also eligible to score it.

D4 (cross_disciplinary_relevance): This asks whether framing and definitions are accessible to readers from neighbouring fields and whether any interdisciplinary claims are backed up. It belongs to the perspective seat and I do not score it.

D5 (writing_and_structure): This covers organisation, clarity, figure and table quality and adherence to conventions. It belongs to the editor-in-chief seat and I do not score it.

D6 (venue_fit_and_contribution): This covers fit to the configured venue and the originality and significance of the contribution. It belongs to the editor-in-chief seat and I do not score it.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: a design whose manipulations isolate the claimed cause, outcome metrics and thresholds fixed in advance or shown robust, reported seeds and run counts, uncertainty intervals on headline numbers, and enough sampler and model detail to reproduce
what_triggers_block: a headline quantitative claim rests on a single run or unreported seeds, or on a threshold or metric choice whose sensitivity is not shown, so that the central number could change materially under a reasonable alternative
what_triggers_warn: secondary results lack intervals or seed counts, some configuration details are missing, or a robustness check covers only part of the threshold or metric space
what_triggers_fatal: the central experiment cannot discriminate between the claimed mechanism and its stated alternatives, or the reported data contradict the headline conclusion

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: formal hypotheses that are checked on the quantities actually measured, predictions stated before results that could have failed, and conclusions whose strength matches the evidence
what_triggers_block: a central conclusion invokes a formal result whose hypotheses are not verified for the measured quantities, or a stated prediction is framed so that no plausible outcome would have refuted it
what_triggers_warn: some claims overstate the generality of the evidence, or the link between a formal statement and an experiment needs an additional unstated assumption
what_triggers_fatal: the core thesis is internally contradictory or the main evidence, read correctly, supports the opposite conclusion

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
