## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat). From an outsider's angle, this asks whether the way results are produced (derivations, simulations, training runs, statistics, released code and artefacts) is sound enough that a reader outside the immediate subfield could rerun or audit them; I will not score it, but rigor gaps that change what an adjacent-field reader may safely conclude feed my own dimension.

D2 (domain_accuracy, mandatory, owned by the domain seat). This asks whether the paper states the core field's facts, terms and prior results correctly. I do not score it; where terminology borrowed from a neighbouring field is used, its correctness bears on whether that neighbouring field can read the work, which I note under D4.

D3 (argumentative_coherence, mandatory, owned by the devil's-advocate seat, also eligible for methodology). This asks whether the thesis hangs together and whether the evidence carries the claims without fallacy. I do not score it, but an inference that silently moves from an idealised object to a deployed system is both a coherence issue and a cross-disciplinary misreading risk, and I will flag the latter.

D4 (cross_disciplinary_relevance, high priority, my dimension). This asks whether framing, definitions and implications can be understood and correctly used by readers from adjacent fields, here especially privacy, security and data-governance practitioners, and whether any interdisciplinary or practical claims (about leakage, replication, data-holder use, mitigations, dual-use) are actually substantiated and bounded where those readers will see the bounds.

D5 (writing_and_structure, normal, owned by the journal-fit seat). This asks whether the manuscript is well organised, clear, has good figures and tables, and follows venue conventions such as page limits. I do not score it; placement of caveats between main text and appendix is relevant to D4 and will be discussed there only.

D6 (venue_fit_and_contribution, mandatory, owned by the journal-fit seat). This asks whether the work suits the target venue and makes an original, significant contribution for its readership. I do not score it; practical significance to adjacent communities is evidence I may report but not a vote.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: Whether the setting, assumptions and key quantities are defined so an adjacent-field reader (privacy, security, data governance) can tell which results concern an idealised object versus trained or deployed systems; whether practical or societal claims (leakage, mitigation, data-holder use, dual-use) are backed by evidence of matching scope; whether limitations and scope caveats appear in the main text where such a reader would see them; whether relevant adjacent-field concepts and metrics are used correctly and connected.
what_triggers_block: A practical or security-relevant claim aimed at adjacent-field readers rests on assumptions or parameters that are never connected to real systems and the main text gives no bound on its transfer, so a careful outside reader would likely draw a materially wrong operational conclusion.
what_triggers_warn: Practical or interdisciplinary implications are stated with scope caveats that exist but are placed mainly in appendices or are vague, or an adjacent-field concept or metric is used loosely, so the claims are usable only after the reader reconstructs the boundary themselves.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
