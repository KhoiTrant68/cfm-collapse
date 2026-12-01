## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat). From a practitioner's standpoint this dimension asks whether the experimental design, data handling, statistics and released artefacts are solid enough that an engineer could rerun the study and trust the numbers before building tooling on them. I do not score it; I note only where reproducibility gaps change what a deployment team could do with the findings.

D2 (domain_accuracy, mandatory, owned by the domain seat). This dimension asks whether the claims match current evidence in the field and whether prior work is described correctly. I do not score it; for my purposes it matters mainly as the question of whether the paper positions itself correctly against existing replication-detection, attribution and mitigation work.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate with methodology also eligible). This dimension asks whether the central thesis hangs together and whether the evidence actually carries the stated conclusions without logical gaps. I do not score it; I will flag only practical-relevance claims that outrun the evidence, and leave the internal logic to those seats.

D4 (cross_disciplinary_relevance, high priority, owned by me). This dimension asks whether the framing, definitions and implications are usable by readers outside the immediate theory community, in my case engineers who deploy image generators and build replication-checking, attribution and sampling-time mitigation tools, and whether every claim of practical or interdisciplinary value is actually substantiated rather than asserted. It is the dimension I score.

D5 (writing_and_structure, normal, owned by the editor-in-chief seat). This dimension asks whether the manuscript is organised and written clearly, with figures and tables that communicate, and whether it follows the conventions of its format. I do not score it; I will mention exposition only where it blocks an adjacent-field reader.

D6 (venue_fit_and_contribution, mandatory, owned by the editor-in-chief seat). This dimension asks whether the work fits its venue and makes an original, significant contribution. I do not score it, and I make no venue-fit claim of any kind.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: Whether key terms are defined accessibly for practitioners; whether stated practical implications (mitigation, detection, attribution, deployment) are each backed by a reported experiment or explicitly labelled as speculative; whether the gap between the studied setting and production-scale conditioned generators is acknowledged and scoped; whether the paper connects to adjacent practice such as provenance, attribution and safety tooling.
what_triggers_block: A headline claim of practical utility (for example a usable mitigation or intervention recipe) is asserted in abstract, introduction or conclusion with no supporting experiment and no operational prerequisite stated, such that a practitioner reading it would be materially misled about what can be deployed.
what_triggers_warn: Practical implications are plausible but under-substantiated or under-scoped, such as missing operational prerequisites, a transfer to larger or conditioned models implied without evidence, or definitions that an adjacent-field reader cannot follow without the theory background.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
