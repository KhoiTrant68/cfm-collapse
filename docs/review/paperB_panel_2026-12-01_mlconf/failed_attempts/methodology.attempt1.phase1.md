## Contract Paraphrase

D1 (methodology_rigor), mandatory, owned by this seat. I read this as: does the experimental design actually isolate the effect the paper attributes to it, are the measurements defined so that a different team could re-derive every headline number, is uncertainty quantified at the right unit of analysis (per-sample readouts, per-model runs, per-seed variation), and are the artefacts needed to re-run or re-score the experiments (code, checkpoints, per-sample outputs, compute budget) described or released. For an empirical deep-learning paper at a top ML conference, the bar includes controls for each intervention, sensitivity of any thresholded statistic to its threshold, more than one training run where a claim depends on a trained model, and confidence intervals that reflect the dominant source of variance rather than only sampling noise within one run.

D2 (domain_accuracy), mandatory, owned by the domain seat. From a methodology standpoint this asks whether the paper's statements about prior results and domain facts are correct; I do not score it, but I note that a methodology claim framed as "consistent with prior work" depends on prior protocols being comparable to the present one.

D3 (argumentative_coherence), mandatory, owned by the devil's-advocate seat and also eligible for this seat. From the methodology angle I read it as: do the stated conclusions follow from the evidence actually produced, at the strength stated? Quantified headline claims (bounds, fractions, critical times or noise levels) must be supported by the experiments that produced them, under the conditions those experiments covered, without silent extrapolation across models, seeds, thresholds or training recipes, and the paper's internal statements of the same quantity must agree with each other.

D4 (cross_disciplinary_relevance), high priority, owned by the perspective seat. Methodologically this concerns whether definitions and measurement conventions are stated clearly enough for adjacent-field readers to reuse them; I do not score it.

D5 (writing_and_structure), normal priority, owned by the editor-in-chief seat. From my angle the relevant part is whether methods, figures and tables carry enough labelling (units, n, error-bar definitions) to be read without guessing; I do not score it.

D6 (venue_fit_and_contribution), mandatory, owned by the editor-in-chief seat. Methodologically, a contribution is only as significant as the evidence base permits; I do not score venue fit or originality.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: interventions with matched controls; thresholded statistics reported with sensitivity sweeps; per-model and per-seed replication where conclusions depend on a trained network; confidence intervals at the correct unit of analysis; stated compute, released checkpoints, code and per-sample outputs sufficient to recompute headline numbers
what_triggers_block: a headline quantitative claim rests on a single training run or single threshold with no replicate or sensitivity check, or a key confound in the intervention protocol is unaddressed, but the gap is repairable with additional runs or analyses within a revision
what_triggers_warn: uncertainty or reproducibility reporting is incomplete in secondary results, or robustness checks exist but leave some thresholds, seeds or recipes untested, without overturning the headline claims
what_triggers_fatal: the core measurement is invalid by construction (for example the readout is circular with the selection criterion, or the intervention cannot distinguish the claimed mechanism from a trivial alternative), so no additional runs within the stated design could support the main claim

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: each quantified headline claim traced to the experiment that produced it, with stated scope of models, seeds, thresholds and recipes; consistency of the same quantity across abstract, main text and appendix; claims hedged to the strength of the evidence
what_triggers_block: a headline claim is stated more generally or more precisely than the supporting experiments allow, or numbers for the same quantity disagree across sections, in a way that a revision of claims or added evidence can fix
what_triggers_warn: some claims are phrased slightly beyond their evidence or scope qualifiers are missing in places, while the central conclusions remain supported
what_triggers_fatal: the central thesis contradicts the paper's own reported results, so the conclusion cannot be reconciled with the evidence by rewording or added runs

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
