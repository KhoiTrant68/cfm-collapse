## Contract Paraphrase

D1 (methodology_rigor): From a methodology seat, this dimension asks whether the experimental design can actually answer the questions posed: whether measured quantities correspond to the objects the theory is about, whether interventions are controlled and falsifiable, whether seeds, sample counts, uncertainty intervals and discrimination metrics are reported so that a skeptical reader can judge effect size and stability, and whether code, configurations and thresholds are documented well enough for an independent group to reproduce the numbers.

D2 (domain_accuracy): This dimension concerns whether claims match current domain evidence and whether prior work and terminology are represented correctly. It is owned by the domain seat; from a methodology standpoint I note only that methodological claims borrowed from prior work should be cited accurately, but I will not score it.

D3 (argumentative_coherence): Here the question is whether the central thesis follows from the evidence without logical gaps: whether theorem hypotheses are verified rather than assumed for the empirical setting, whether headline percentages survive reasonable changes of threshold or metric, whether correlational evidence is presented as causal, and whether conclusions stay inside the scope of what the experiments test.

D4 (cross_disciplinary_relevance): This dimension asks whether framing and definitions are accessible to readers from adjacent fields and whether interdisciplinary claims are substantiated. It belongs to the perspective seat and is outside my scoring remit.

D5 (writing_and_structure): This covers organisation, clarity, figure and table quality and adherence to venue conventions. It belongs to the editor seat; I will mention presentation only where it obstructs verification of methods.

D6 (venue_fit_and_contribution): This asks whether the work fits the configured venue and makes an original, significant contribution. It belongs to the editor seat and I make no venue-fit claim.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: measured quantities that match the theoretical objects, controlled interventions with pre-stated predictions, multiple seeds, confidence intervals, discrimination metrics with stated thresholds, and enough configuration detail to reproduce
what_triggers_block: a headline quantitative claim rests on a single seed or an unreported threshold choice with no sensitivity analysis or uncertainty interval, so its stability cannot be judged
what_triggers_warn: uncertainty reporting, seed counts, or threshold sensitivity is incomplete for secondary results while the headline results are adequately supported
what_triggers_fatal: the central experiment cannot in principle falsify the stated hypothesis, or the measured quantity is a different object from the one the theorem constrains, so the evidence is uninformative about the claim

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: whether theorem hypotheses are checked for the empirical setting, whether headline figures are robust to metric choice, and whether causal language is matched by interventional evidence
what_triggers_block: a central conclusion depends on theorem hypotheses that are assumed rather than verified for the measured quantities, or on causal wording supported only by correlation
what_triggers_warn: some conclusions overreach the tested scope or rely on unstated robustness, but the core thesis remains supported by the presented evidence
what_triggers_fatal: the core thesis is contradicted by the paper's own reported evidence or rests on a logically invalid inference that no revision of wording could repair

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
