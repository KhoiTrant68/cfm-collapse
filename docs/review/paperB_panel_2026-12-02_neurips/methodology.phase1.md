## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by my seat). From a methodology standpoint this dimension asks whether the empirical design can actually answer the questions posed: whether interventions on trained networks isolate the quantity they claim to isolate, whether readouts are informative rather than true by construction, whether model comparisons are free of uncontrolled confounds, whether sample sizes, seeds and datasets are adequate for the claimed generality, whether uncertainty is reported with correctly specified intervals, and whether the released materials let an independent group regenerate the reported numbers.

D2 (domain_accuracy, mandatory, owned by the domain seat). This dimension concerns whether claims match current evidence in the field, whether prior work is represented correctly, and whether terminology and cited results are accurate. I do not score it; methodological observations that bear on it are passed through the review body only as context.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate, eligible for my seat). For methodology this means checking that the chain from measured readouts to headline conclusions holds: that conclusions follow from the intervention itself rather than from analyst-chosen conventions, that results acknowledged as bookkeeping or trivially guaranteed are not later reused as evidence, and that internal statements about registration, robustness and scope are consistent across main text and appendix.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat). This dimension asks whether framing and definitions are accessible to readers in adjacent fields and whether interdisciplinary claims are supported. It is outside my eligible set and I will not score it.

D5 (writing_and_structure, normal, owned by the editor seat). This dimension covers organisation, clarity, figure and table quality, and adherence to venue conventions such as page limits. I will not score it, though I may note where presentation hides a methodological caveat.

D6 (venue_fit_and_contribution, mandatory, owned by the editor seat). This dimension asks whether the work fits the target venue and makes an original, significant contribution for its readership. It is outside my eligible set and I will not score it.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Interventions that isolate the claimed causal quantity; readouts that are not guaranteed by construction; controlled comparisons between model groups; adequate datasets, seeds, samplers and sample counts for the stated scope; correctly specified uncertainty intervals; robustness of thresholds and conventions; released code, weights and data sufficient to regenerate reported numbers.
what_triggers_block: A headline quantitative conclusion depends materially on an analyst-chosen convention or threshold without a sensitivity analysis showing it survives, or a key comparison is confounded by an uncontrolled factor that the design cannot separate from the claimed cause.
what_triggers_warn: Sample adequacy, interval specification, registration provenance or reproducibility affordances fall short of the field bar in ways that weaken but do not overturn the main conclusions.
what_triggers_fatal: The central readout is shown to be true by construction or otherwise uninformative about the claimed mechanism, so that no reported result can test the main claim.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Conclusions that follow from the evidence presented; consistent handling of acknowledged caveats between main text and appendix; no reuse of self-declared bookkeeping or trivially guaranteed results as supporting evidence; scope statements matched to the evidence base.
what_triggers_block: The main-text narrative relies on results the paper itself declares bookkeeping, by construction, or inconclusive as evidence for a headline claim, or the headline wording asserts more than the robustness ranges permit.
what_triggers_warn: Specific claims overreach their evidence or main-text and appendix statements are inconsistent in ways that require rewording but leave the central thesis intact.
what_triggers_fatal: The central thesis is internally contradicted by the paper's own reported results, so no rewording can reconcile claim and evidence.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
