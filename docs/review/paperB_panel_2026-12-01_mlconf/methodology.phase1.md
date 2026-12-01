## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by me): I read this as asking whether the empirical design can actually support the causal and quantitative claims made, judged by the bar of a top ML conference. For an empirical science-of-models submission this means: interventions and ablations are designed so that the effect attributed to the manipulated factor is not explained by a co-varying factor (training recipe, model size, data subset, evaluation convention); per-sample and aggregate readouts come with an uncertainty statement whose resampling unit matches the source of variation (samples, seeds, training runs); thresholds and operational definitions are fixed in advance or shown to be robust; and the paper releases or describes enough (code, checkpoints, seeds, compute, raw per-sample outputs) for a third party to recompute its headline numbers.

D2 (domain_accuracy, mandatory): Whether claims about the field's prior evidence, terminology and established results are correct. From a methodology angle this touches on whether prior measurement conventions are reported faithfully, but scoring belongs to the domain seat and I do not score it.

D3 (argumentative_coherence, mandatory, shared with the devil's advocate): Whether the central thesis follows from the evidence without fallacies. From the methodology side, this is the link between what was measured and what is claimed: a quantified headline should be no stronger than its supporting design allows, scope qualifiers in the conclusion should match the tested conditions, and alternative explanations that the design cannot rule out should be acknowledged rather than argued away.

D4 (cross_disciplinary_relevance, high): Whether framing and definitions are accessible to adjacent-field readers. Methodologically, clear operational definitions help here, but this dimension is owned by the perspective seat and I do not score it.

D5 (writing_and_structure, normal): Organisation, clarity, figure and table quality and venue conventions. Reporting completeness of tables overlaps with my concerns, but the dimension is scored by the editor seat.

D6 (venue_fit_and_contribution, mandatory): Whether the work fits the target venue and is original and significant. Whether the evidence survives a page-limited main text is relevant context for me, but I do not score this dimension.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Intervention designs free of obvious confounds; uncertainty intervals with the correct resampling unit; multiple seeds or training runs behind any quantitative headline; robustness of operational thresholds; complete compute, checkpoint, seed and data-split reporting; released per-sample outputs that allow recomputing headline numbers.
what_triggers_block: A headline quantitative claim rests on a single training run or a single threshold choice with no replicate or sensitivity analysis, or a key comparison co-varies an uncontrolled factor that could produce the effect, while the fix is feasible within one revision cycle.
what_triggers_warn: Uncertainty is reported but with a resampling unit narrower than the claim's scope, robustness checks exist but leave some thresholds or conventions unprobed, or reproducibility details are partial so that some reported numbers cannot be recomputed.
what_triggers_fatal: The core measurement is shown to be invalid for its stated purpose, or a headline result is arithmetically inconsistent with the paper's own reported data in a way that reverses the main conclusion.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Whether headline quantifiers, scope words and causal language in abstract and conclusion are matched by the tested conditions; whether alternative explanations the design cannot exclude are acknowledged.
what_triggers_block: The central thesis or its headline number is stated more strongly or more generally than the design supports, in a way that changes what a reader would conclude, and requires restructuring the claims.
what_triggers_warn: Individual claims overreach their tested scope or omit a plausible alternative explanation, but the central thesis survives once wording is tightened.
what_triggers_fatal: The central thesis is contradicted by the paper's own reported evidence.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
