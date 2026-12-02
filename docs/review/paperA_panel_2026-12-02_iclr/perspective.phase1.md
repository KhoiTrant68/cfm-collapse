## Contract Paraphrase

D1 (methodology_rigor). From my seat this dimension asks whether the way results are produced and reported would let a reader from an adjacent area, for example a privacy auditor, reproduce and trust them. It is owned by the methodology seat; I will not score it, but I may note where reproducibility gaps change what a practitioner could safely conclude.

D2 (domain_accuracy). This asks whether statements about the home field and about prior work are factually correct. It belongs to the domain seat. From a cross-disciplinary angle I only care that statements about neighbouring literatures (privacy, extraction, membership inference) are not misrepresented, and I will raise such points as comments rather than scores.

D3 (argumentative_coherence). This asks whether the central thesis hangs together and whether the evidence supports each claim without logical slips. It is scored by the devil's advocate and methodology seats. My contribution is limited to flagging places where an implication drawn for an outside audience outruns the argument.

D4 (cross_disciplinary_relevance). This is my dimension. It asks whether a reader from an adjacent field can follow the framing and definitions, and whether every claim that reaches into another field (here, privacy, data replication, auditing, and deployed generation pipelines) is actually backed by what the work establishes, with its limits stated where such a reader would look. Claims about real-world risk or protection must be calibrated to the evidence and the setting in which it was obtained.

D5 (writing_and_structure). This asks about organisation, clarity, figures and tables, and venue conventions. It is the editor's dimension; I will not score it.

D6 (venue_fit_and_contribution). This asks whether the work suits the target venue and makes an original, significant contribution. It is the editor's dimension; I will not score it, though my view of practical significance may inform the editor.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: Whether privacy, replication, auditing and deployment implications are stated in terms an adjacent-field reader can use, each tied to a proved or measured result, with the gap between the idealised setting and trained or deployed systems stated where the implication is made, and whether threat-model terms (attacker, auditor, owner, extraction criterion) are defined.
what_triggers_block: A headline or broader-impact claim tells adjacent-field readers that an intervention protects against or enables data extraction in real trained systems when the work only establishes it for an idealised object, with no caveat at the point of the claim, so that a practitioner would likely act on a false guarantee.
what_triggers_warn: Implications for privacy or practice are plausible and broadly caveated but some are stated without their limits nearby, rely on undefined threat-model terms, or use adjacent-field vocabulary loosely enough that a reader from that field could misread their scope.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
