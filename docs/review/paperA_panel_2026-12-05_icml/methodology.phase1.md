## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by this seat). For a primarily theoretical machine-learning submission, rigor means that every stated result is proved under hypotheses that are written down, that the proof steps actually close (no hidden uniformity, no asymptotic step passed off as an exact bound, no missing direction of an equivalence), and that any computational evidence is designed so that it could have failed: stopping rules, tolerances, and error bounds are stated, certified quantities are distinguished from finite-time proxies, and the code and data needed to repeat the computations are described well enough to reproduce them.

D2 (domain_accuracy, mandatory, owned by the domain seat). The claims must match what is currently known in the field, prior results must be cited and characterised correctly, and the technical vocabulary of the area must be used without factual error. This seat does not score it, but notes that domain accuracy and proof correctness interact when a claim about prior work frames what is new.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate but also eligible to this seat). The central thesis must be internally consistent from abstract to appendix: the headline wording must not exceed what the theorems give (for example quantifiers such as almost every versus every, sufficiency versus necessity, measure-zero sets under which measure), the evidence chain from lemma to theorem to stated consequence must be unbroken, and no fallacy or equivocation may carry the main argument.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat). Definitions, framing and implications should be understandable to readers in adjacent fields, and any claim that reaches across disciplines must be supported rather than asserted.

D5 (writing_and_structure, normal, owned by the editor seat). Organisation, clarity, figures and tables, and adherence to venue conventions such as page limits and the division between main text and supplementary material.

D6 (venue_fit_and_contribution, mandatory, owned by the editor seat). The work must suit the configured venue and offer an original and significant contribution for its readers.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Complete proofs of every main-text theorem with explicit hypotheses; both directions of every iff or exactly-when claim; rigorous rather than heuristic reductions between low-dimensional model problems and the general statements; correct handling of degenerate or nonhyperbolic cases either proved or explicitly excluded; numerical checks with stated tolerances, stopping rules, and a priori or a posteriori error control, designed so they can fail; separation of certified results from uncertified proxies; reproducibility details (code, seeds, data, parameters).
what_triggers_block: A main-text theorem whose proof has a gap that cannot be closed by a local fix within a revision cycle, or a claimed equivalence with only one direction proved, or a key numerical claim that rests on a check that cannot fail or lacks any error control, where the gap materially affects a headline claim but the core result plausibly survives after substantial repair.
what_triggers_warn: Proofs that are correct in substance but have local gaps, unstated regularity or genericity assumptions, constants or uniformity left implicit, uncovered edge cases that are acknowledged but not resolved, or numerical evidence reported without error bars or with finite-time proxies, none of which changes a headline claim.
what_triggers_fatal: A demonstrable mathematical error or counterexample that falsifies a central theorem as stated, or a core result whose only support is a heuristic or numerical argument presented as a proof, so that the main contribution does not stand.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Whether abstract, introduction and conclusion statements match the precise theorem statements in quantifier, measure, and scope; whether each consequence drawn in the main text follows from the cited results; whether the main text alone carries the claims or depends on appendix content not summarised; consistency of notation and definitions across sections.
what_triggers_block: A headline claim in the abstract or introduction that is materially stronger than any proved statement (for example a universal claim backed only by an almost-everywhere result, or a characterisation backed only by a sufficient condition), requiring rewriting of the contribution statement.
what_triggers_warn: Local overstatements, inconsistent quantifiers or terminology between sections, or main-text claims that are only verifiable from the appendix, which can be fixed by rewording without changing the results.
what_triggers_fatal: The central thesis is self-contradictory or rests on an equivocation such that, once the equivocation is removed, the argument for the main claim collapses.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
