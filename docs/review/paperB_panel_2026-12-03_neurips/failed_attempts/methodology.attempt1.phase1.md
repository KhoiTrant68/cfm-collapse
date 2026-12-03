## Contract Paraphrase

D1 (methodology rigor, mandatory, owned by this seat): I read this as asking whether the empirical design can actually answer the questions it poses. For an empirical study of trained generative models that means: do the controls isolate the quantity they are claimed to isolate, are design confounds (training recipe, dataset size, number of training runs, sampler choice) separated from the factor of interest, is uncertainty quantified at the level the claims generalise to (training runs and data subsets, not only generated samples), are the operational definitions and thresholds subjected to sensitivity analysis, and is enough detail given (code, configurations, seeds, compute) for an independent group to reproduce the numbers.

D2 (domain accuracy, mandatory, owned by the domain seat): Claims should match the current state of evidence in the field, prior work should be represented fairly, and technical terms and cited results should be used correctly. From a methodology perspective I only note where a methodological claim depends on a cited result, but I do not score this dimension.

D3 (argumentative coherence, mandatory, owned by the devil's advocate, eligible for this seat): The central thesis must be internally consistent and the evidence must carry the strength of each claim as stated. From the methodology side this is about the inferential status of claims: whether "no difference" is presented as equivalence without a margin or test, whether post hoc readings are presented as if they were pre-stated, whether a causal attribution is made where only a correlational or confounded contrast exists, and whether hedges in one section are dropped in another (abstract, introduction, conclusion).

D4 (cross-disciplinary relevance, high priority, owned by the perspective seat): Definitions, framing and implications should be understandable to readers in neighbouring fields, and any claim that reaches beyond the immediate subfield should be supported. I do not score this dimension.

D5 (writing and structure, normal priority, owned by the journal-fit seat): Organisation, clarity, figures and tables, and adherence to the venue's format conventions, including whether the main text alone carries the claims within the page limit. I do not score this dimension, though I may note where a methodological detail needed to judge a claim exists only in an appendix.

D6 (venue fit and contribution, mandatory, owned by the journal-fit seat): Whether the work suits the target venue and offers an original and significant contribution to its readers. I do not score this dimension.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Whether each control isolates its target quantity with confounds named and addressed; whether contrasts between model conditions are free of training-recipe and data-size confounds; whether uncertainty is quantified across training runs, data subsets and seeds rather than only across generated samples; whether thresholds and conventions are given sensitivity analyses; whether code, configurations and seeds suffice for reproduction.
what_triggers_block: A headline contrast or control is confounded by an unaddressed design difference that could plausibly produce the effect on its own, or uncertainty is quantified only at a level below the one the headline claim generalises to, such that the reported intervals do not support the stated conclusion; repairable by added controls, runs or re-analysis.
what_triggers_warn: Design limitations or sensitivity gaps are present and acknowledged but only partially addressed, for example few training seeds, a single dataset or sampler, or thresholds with limited sensitivity analysis, without overturning the main conclusions.
what_triggers_fatal: The core measurement or control is invalid in a way that cannot be repaired within revision, for example the primary quantity is undefined, circular, or computed incorrectly so that the main result has no evidential support.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Whether the strength of each claim matches its inferential status: similarity claims backed by equivalence margins or tests, causal attributions backed by isolating designs, post hoc findings labelled as such and separated from pre-stated predictions, and hedges kept consistent between abstract, main text and conclusion.
what_triggers_block: A central claim is stated more strongly than its evidence permits, such as asserting sameness from an absence of detected difference, or attributing an effect to one factor when the design confounds it with others, and this claim carries the paper's thesis.
what_triggers_warn: Secondary claims overreach or post hoc readings are insufficiently flagged, or scope hedges are inconsistent across sections, while the central thesis remains supported as stated.
what_triggers_fatal: The central thesis contradicts the paper's own reported evidence or is internally inconsistent such that no reading of the results supports it.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
