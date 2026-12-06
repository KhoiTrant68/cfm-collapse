## Contract Paraphrase

D1 (methodology_rigor). From an adversarial stance, this asks whether the way results are produced (derivations, numerical checks, any experiments, and the artefacts a reader would need to rerun them) would survive a hostile referee: are the checks designed so that they could have failed, are tolerances and numerical procedures stated, and could an outsider reproduce the evidence. I do not score this; it belongs to the methodology seat, but I will report weaknesses I encounter.

D2 (domain_accuracy). Adversarially, this asks whether the paper misstates what is already known about flow matching, guidance, composition and memorisation, for instance by attributing claims to prior work that prior work does not make, or by presenting known facts as new. Not my scoring remit; findings only.

D3 (argumentative_coherence). This is my dimension. It asks whether the central thesis holds together: whether each headline claim follows from the stated assumptions and proofs, whether the scope of the theorems matches the scope of the prose claims, whether hidden assumptions are doing the work, whether there are internal contradictions between sections, and whether a simpler or rival explanation accounts for the same conclusions. A paper fails here when the main conclusion does not follow from what is shown.

D4 (cross_disciplinary_relevance). Adversarially, this asks whether the framing oversells relevance to practitioners or adjacent fields, e.g. claiming implications for trained models when results concern an idealised object. Not my scoring remit; findings only.

D5 (writing_and_structure). This asks whether the organisation lets a reader find and check the claims, whether figures and tables say what the text says they do, and whether venue conventions such as page limits are respected. Not my scoring remit; findings only.

D6 (venue_fit_and_contribution). This asks whether the work is original and significant enough for the configured venue's readership, and whether the contribution is more than a restatement of known results. Not my scoring remit; findings only.

## Scoring Plan

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Whether each headline claim in the abstract, introduction and conclusion is actually delivered by a stated theorem or verified check under assumptions that the prose discloses; scope drift between theorem hypotheses and prose claims; internal contradictions between sections; circular or hidden assumptions; and whether a more parsimonious rival account explains the same conclusions.
what_triggers_block: A headline claim relied on for the contribution is stronger than what the proofs or checks establish, or rests on an undisclosed assumption, such that the claim must be rewritten or re-proved but the core thesis can survive a scoped restatement.
what_triggers_warn: Localised scope drift, overstated wording, an unacknowledged edge case, or a tension between sections that does not undermine the main conclusion but needs qualification or an explicit caveat.
what_triggers_fatal: The central thesis is contradicted by the paper's own results or proofs, or its main conclusion does not follow from the presented arguments under any repair short of a different paper.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
