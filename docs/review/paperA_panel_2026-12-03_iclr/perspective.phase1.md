## Contract Paraphrase

D1 (methodology_rigor): from an outside reader's view, this asks whether the study design, the handling of any data or numerical experiments, the reporting of statistics, and the material offered for reproduction would satisfy a careful referee in the paper's own field. It is a mandatory dimension owned by the methodology seat; I will not score it, though practical-scope concerns I raise may bear on it.

D2 (domain_accuracy): this asks whether the claims agree with what the field currently knows, whether earlier work is described faithfully, and whether field-specific terms and results are used without factual error. It is mandatory and owned by the domain seat; I will not score it.

D3 (argumentative_coherence): this asks whether the central thesis holds together, whether the evidence actually carries each claim, and whether any reasoning error undermines the main argument. It is mandatory and owned by the devil's advocate (with methodology also eligible); I will not score it.

D4 (cross_disciplinary_relevance): this is my dimension. It asks whether the framing, the definitions and the stated implications can be understood and used by readers from neighbouring fields, and whether any claim that reaches into another field (for example privacy, security, auditing, or applied generative-model practice) is backed by evidence or argument adequate to that other field's standards. It is high priority but not mandatory, so it can block or warn but has no fatal class.

D5 (writing_and_structure): this asks whether the manuscript is well organised, clearly written, has good figures and tables, and follows the venue's conventions. It is a normal-priority dimension owned by the editor-in-chief seat; I will not score it.

D6 (venue_fit_and_contribution): this asks whether the manuscript suits the target venue and makes an original, significant contribution for that venue's readers. It is mandatory and owned by the editor-in-chief seat; I will not score it.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: Whether claims stated in the language of an adjacent field (privacy, extraction or membership-inference threat models, replication auditing, practical sampler behaviour) are explicitly scoped, use that field's accepted definitions, state the adversary or practitioner assumptions, and are supported by evidence proportionate to how strongly they are worded; whether key definitions and the practical takeaway are accessible from the main text to a non-specialist reader; and whether the broader-impact discussion is proportionate.
what_triggers_block: A headline or abstract-level claim framed as a practical or adjacent-field consequence (security, privacy, auditing, or behaviour of deployed samplers) rests on no supporting evidence or argument beyond an idealised setting, and the main text does not scope it, so an adjacent-field reader would be materially misled about what was shown.
what_triggers_warn: Adjacent-field claims are directionally supported but overstated, loosely scoped, or use that field's terms without its standard definitions or threat-model assumptions; or the practical relevance depends on quantities or conditions the paper does not show to be attainable, and this is acknowledged only partly or only outside the main text.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
