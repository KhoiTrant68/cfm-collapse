## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat): from an editorial standpoint, this asks whether the experimental design, the handling of models and data, the way statistics and uncertainty are reported, and the material provided for reproduction would survive scrutiny by a careful reviewer in the field. I do not score it, but a weakness here limits how strongly any significance claim can be made.

D2 (domain_accuracy, mandatory, owned by the domain seat): this asks whether the claims agree with current evidence in the field, whether prior work is described fairly and correctly, and whether technical terms and cited results are used accurately. I do not score it, but a misdescribed prior result directly affects how large the claimed contribution really is.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate seat with methodology also eligible): this asks whether the central thesis holds together, whether the evidence actually supports each claim as worded, and whether any logical gap undermines the main argument. I do not score it.

D4 (cross_disciplinary_relevance, high priority, owned by the perspective seat): this asks whether framing, definitions and implications are readable for researchers in neighbouring areas, and whether any claim that crosses fields is properly backed. I do not score it.

D5 (writing_and_structure, normal priority, owned by me): this asks whether the manuscript is well organised, clearly written, uses figures and tables well, and follows the conventions of the target venue type. For a top ML conference that includes whether the work can be fitted into the page limit of a main text while keeping the evidence that carries the main claim, with the rest moved to an appendix.

D6 (venue_fit_and_contribution, mandatory, owned by me): this asks whether the manuscript suits the intended venue and readership and whether it makes an original and significant contribution for that audience. For a top ML conference this means a clear delta over the closest prior work, generality beyond one setting, honest disclosure of overlap with related submissions by the same authors, and claims scaled to the evidence.

## Scoring Plan

### D5: writing_and_structure
dimension_id: D5
what_to_look_for: Whether the main finding is stated and shown in the abstract, introduction and first figure; whether sections follow a logical order; whether figures and tables are readable and self-contained; and whether a page-limited conference main text can hold the core claim and its key evidence with the rest moved to an appendix.
what_triggers_block: The core result cannot be understood from the main text without the appendix, or the material that carries the main claim cannot fit a conference-length main text without removing the evidence that supports it.
what_triggers_warn: The manuscript is organised for a long journal format, the key message appears late or is spread over many sections, or several figures or tables need restructuring or condensing before conference submission, while the core argument is still followable.

### D6: venue_fit_and_contribution
dimension_id: D6
what_to_look_for: A clearly stated delta over the closest prior work; evidence that the finding generalises across several models, datasets and seeds rather than one setting; significance for the broad ML readership; and explicit, adequate disclosure of any overlap with companion or concurrent work by the same authors.
what_triggers_block: The contribution over the closest prior work is unclear or overstated, or the general claim rests on too narrow a set of models, datasets or seeds to convince a conference reviewer, or overlap with a companion work is not disclosed clearly enough to judge dual-submission compliance; each is repairable by revision or added experiments.
what_triggers_warn: The contribution is real and fits the readership, but its significance is under-argued, the generality is supported by limited though non-trivial breadth, or the overlap disclosure is present but should be made more precise.
what_triggers_fatal: The central contribution is already established in prior work or is substantially the same as a companion submission, so that no revision within the scope of this paper can make it an original contribution for a top ML conference.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
