## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by this seat). From a methodology standpoint this asks whether the experimental design can actually answer the questions posed: whether controls isolate the quantity they are claimed to isolate, whether confounds between compared conditions are named and handled, whether uncertainty is quantified at the level that matches the claim (samples versus training runs versus datasets), whether operational definitions and thresholds are stated and their sensitivity examined, and whether code, data, seeds and settings are reported well enough for an independent group to reproduce the numbers.

D2 (domain_accuracy, mandatory, owned by the domain seat). This concerns whether the claims match the current body of evidence in the field, whether prior work is represented fairly, and whether technical terms and cited results are used correctly. I do not score it; methodologically it matters to me only where a mis-stated prior result changes what a control or baseline is supposed to show.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate seat, also eligible for this seat). For me this is the inferential link between evidence and conclusion: whether stated claims are of the strength the data license (for example, an absence of a detected difference presented as equivalence), whether pre-stated predictions are kept separate from post hoc readings, whether causal language is matched by an interventional or otherwise identifying design, and whether the central thesis stays consistent across sections.

D4 (cross_disciplinary_relevance, high priority, owned by the perspective seat). This asks whether framing, definitions and implications are accessible and substantiated for readers in neighbouring fields. I do not score it; methodologically, definitions that are opaque to adjacent readers can also hide what an operationalisation measures.

D5 (writing_and_structure, normal priority, owned by the editor seat). This covers organisation, clarity, figure and table quality, and conformance to venue conventions such as page limits. I do not score it; I note only where presentation hides design details a reader needs to judge validity.

D6 (venue_fit_and_contribution, mandatory, owned by the editor seat). This concerns whether the work fits the target venue and makes an original, significant contribution for its readers. I do not score it; a contribution that rests on an unidentified effect is weaker, but the fit judgement belongs to the editor.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Whether each control isolates the stated quantity with confounds named and addressed, whether compared conditions differ only in the factor of interest or the remaining differences are acknowledged, whether uncertainty is computed at the unit the claim generalises over (training runs, seeds, datasets) rather than only over generated samples, whether thresholds and conventions carry sensitivity analyses, and whether settings, seeds and code are sufficient to reproduce.
what_triggers_block: A headline comparison whose difference can be equally explained by an unaddressed confound in design or reference data, or uncertainty reported only over samples while the claim is about models or training regimes, with no repair or explicit scoping in the main text.
what_triggers_warn: Confounds or design limits that are acknowledged but not controlled, thin replication (few seeds or one dataset), thresholds or conventions whose sensitivity is reported only partially, or reproducibility details that sit only in appendices.
what_triggers_fatal: The central empirical claim rests on a measurement that does not measure what it is said to measure, or on numbers that cannot be reconciled with the described procedure, so that no revision short of a new experiment could support the claim.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Whether the strength of each conclusion matches its inferential support, whether claims of sameness are backed by equivalence margins or only by non-significance, whether pre-registered or pre-stated predictions are reported alongside their outcomes and kept apart from post hoc analyses, and whether causal or mechanistic language is licensed by the interventional design.
what_triggers_block: A main conclusion asserts equivalence, causation or attribution to a specific factor while the evidence shows only a failure to detect a difference or a correlation with a confounded factor, and the abstract or contribution list states it without qualification.
what_triggers_warn: Hedged claims whose wording in places outruns the evidence, post hoc analyses that are labelled but still drive the narrative, or pre-stated predictions that failed and are reported but whose failure is under-weighted in the conclusions.
what_triggers_fatal: The core thesis is contradicted by the manuscript's own reported results, or its main argument is circular in a way that makes the evidence unable to bear on the claim.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
