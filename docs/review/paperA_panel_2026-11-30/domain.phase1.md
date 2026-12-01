## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat). From a domain-accuracy standpoint this dimension asks whether the experimental and analytical design is the one a specialist in generative-model theory would accept: that numerical checks of theoretical statements are set up so they can actually confirm or refute them, that settings and seeds are reported, and that a reader could rerun them. I do not score it, but I will flag any domain-level mismatch between a claimed theorem and the experiment offered as its illustration.

D2 (domain_accuracy, mandatory, owned by me). This is my dimension. It asks whether the claims agree with what the field currently knows, whether each cited prior result is reported with its actual hypotheses and conclusions, whether the stated novelty over the closest prior results is real, and whether technical terms (score, velocity field, memorisation, generalisation, guidance, composition) are used in their standard senses. Misattribution, an overstated delta over prior work, or a cited theorem quoted outside its stated assumptions all count against it.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate). This asks whether the central thesis hangs together, whether each empirical or formal result actually supports the sentence that summarises it, and whether there are internal contradictions between sections, abstract and results. I do not score it, but a domain-level inconsistency between a headline sentence and a result table is relevant evidence I will report under D2.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat). This asks whether readers from neighbouring areas (statistics, optimal transport, applied generative modelling) can follow the definitions and see why the result matters for them. Not mine to score.

D5 (writing_and_structure, normal, owned by the editor-in-chief seat). This covers organisation, clarity, figures and tables, and conventions. Not mine to score.

D6 (venue_fit_and_contribution, mandatory, owned by the editor-in-chief seat). This asks whether the contribution is original and significant for the intended readership. Not mine to score; my D2 judgement on the size of the delta over prior work is an input to it.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: Correct statement of each cited prior result including its hypotheses; an explicit and accurate delta over the closest prior theorems; standard use of field terminology; claims about learned or trained models consistent with the paper's own evidence and with the current literature on memorisation versus generalisation.
what_triggers_block: A central novelty claim duplicates an existing published result without acknowledgement, or a key cited theorem is applied outside its stated hypotheses in a way that the main argument depends on.
what_triggers_warn: Some prior results are paraphrased with missing or altered hypotheses, the delta over the closest work is overstated or vague, or a headline claim about learned models is in tension with reported evidence, without the core contribution being undermined.
what_triggers_fatal: The core contribution is shown to be already established in prior literature or rests on a domain-level factual error that cannot be repaired by rewriting or narrowing claims.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
