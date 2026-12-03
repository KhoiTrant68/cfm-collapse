## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat). From my side of the fence this dimension asks whether the experimental design, data handling, statistical reporting and the material released for reproduction would let an independent auditor rerun the measurements and get the same numbers. I do not score it; I note only that an audit-facing reader depends on it, because any practical recommendation inherits the reliability of the measurements behind it.

D2 (domain_accuracy, mandatory, owned by the domain seat). This dimension asks whether the claims match current evidence on diffusion models and whether prior work is represented correctly. I do not score it, but from a privacy and security reader's view it matters whether adjacent literatures (training-data extraction, membership inference, replication detection) are described accurately where the work leans on them.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate with the methodology seat also eligible). This asks whether the central thesis holds together and whether the evidence carries the claims without fallacy. I do not score it; my interest is limited to whether the implications drawn for practitioners follow from the evidence actually presented.

D4 (cross_disciplinary_relevance, high priority, owned by me). This asks whether a reader from a neighbouring field, here an auditor of generative models for privacy and copying risk, can follow the framing and definitions, and whether every claim that reaches beyond the core discipline (audit practice, privacy risk, dual use, real-world copying harm) is substantiated and scoped to what was tested. I judge whether definitions of copying and memorisation are commensurable with how the privacy literature measures them, whether practical recommendations are new relative to standard practice there, whether they are feasible for the parties who would actually run them, and whether the broader-impact and safeguards statements are adequate.

D5 (writing_and_structure, normal, owned by the editor-in-chief seat). This asks whether the manuscript is organised, clearly written, uses good figures and tables, and follows venue conventions. I do not score it; for my purposes it matters only whether the implications for adjacent readers are visible in the main text rather than buried in appendices.

D6 (venue_fit_and_contribution, mandatory, owned by the editor-in-chief seat). This asks whether the work fits the venue and makes an original and significant contribution for its readers. I do not score it; my perspective feeds it only indirectly, by indicating whether the practical significance claimed for adjacent communities is real.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: Definitions of copying and memorisation that an extraction or membership-inference auditor can map onto their own metrics; practical audit recommendations that are new relative to standard member versus non-member baselines and feasible for the party who would run them; privacy, harm and dual-use claims scoped to the model class, data scale, conditioning and sampler actually tested; positioning against existing extraction, replication-detection and membership-inference work; an adequate broader-impact and safeguards statement in the main text.
what_triggers_block: A central practical or privacy-facing claim is stated as applying to deployed or production generative models while the evidence comes only from a materially different setting with no scoping caveat, or the headline audit recommendation is presented as novel when it is the established baseline of the adjacent field and no added value is shown, such that adjacent-field readers would be misled about what the work changes.
what_triggers_warn: Adjacent-field framing is present but under-scoped or under-connected, for example audit recommendations whose novelty over standard practice or feasibility for the auditing party is not argued, a copy metric whose relation to partial or semantic replication is not discussed, missing positioning against membership-inference or extraction work, or a thin dual-use or safeguards statement, while the core scientific contribution remains intact.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
