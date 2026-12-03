## Contract Paraphrase

D1 (methodology_rigor). For a theory submission, the design to be examined is the proof architecture and the computational verification that backs it: whether each lemma's hypotheses are actually met where it is invoked, whether solution concepts (classical vs. absolutely continuous, time-measurable coefficients) are fixed and used consistently, whether asymptotic or formal arguments are labelled as such, and whether numerical experiments use integrators, tolerances, stopping rules and reductions that can genuinely distinguish the phenomena being claimed. Reproducibility here means that a competent reader could re-derive the proofs and rerun the numerics from what is stated, with code, seeds and solver settings disclosed.

D2 (domain_accuracy). This dimension asks whether the work represents existing generative-modelling and flow-matching results correctly and uses the field's terminology without factual error. It belongs to the domain seat; from a methodology angle I note only that mis-stated borrowed theorems would feed into rigour, but I do not score it.

D3 (argumentative_coherence). The central thesis must follow from what is proved and measured: the quantifiers in each stated theorem (every trajectory, almost every initial point, open sets, biconditional characterisations) must match the quantifiers the proofs establish, and the headline narrative must not claim more than the theorems plus the numerics jointly support. Internal consistency between main-text statements, appendix proofs and remarks is part of this.

D4 (cross_disciplinary_relevance). This concerns whether definitions and implications are accessible and substantiated for readers in adjacent fields. It belongs to the perspective seat and I do not score it.

D5 (writing_and_structure). This covers organisation, exposition, figures and venue conventions such as page limits. It belongs to the editor seat and I do not score it, though I may mention exposition only where it obscures a proof step.

D6 (venue_fit_and_contribution). This asks whether the work fits the venue and makes an original and significant contribution. It belongs to the editor seat and I do not score it.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Hypotheses of each auxiliary lemma verified at every invocation; consistent solution concept for non-smooth or time-measurable vector fields; invariant-manifold and contraction constants shown uniform where uniformity is used; formal asymptotics explicitly marked non-rigorous; numerical integrators, tolerances, stopping rules and model reductions able to resolve the claimed dynamics, with disclosed settings and code.
what_triggers_block: A load-bearing proof step whose hypothesis is not established or whose constant is not shown uniform, or a numerical protocol that cannot distinguish the claimed outcomes, such that a headline theorem or headline numerical claim is unsupported as stated but plausibly repairable.
what_triggers_warn: Gaps that are local and repairable without changing any theorem statement, such as missing details in a measure-theoretic step, under-specified solver settings, unverified floating-point results presented with appropriate caveats, or reductions justified only heuristically.
what_triggers_fatal: A demonstrable counterexample or logical error that falsifies a headline theorem, or numerical evidence shown to be an artefact that the main claims rest on without independent proof.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Exact agreement between quantifiers in theorem statements and what the proofs deliver; biconditional and threshold characterisations proved in both directions; abstract and introduction claims bounded by the proved results; no circularity between remarks, conjectures and theorems.
what_triggers_block: A headline claim in the main text, such as a biconditional or genericity statement, that is stronger than what the proofs establish and whose correction would change the paper's stated thesis.
what_triggers_warn: Overstatement or ambiguity in wording of claims, or one direction of a characterisation resting on formal or numerical evidence, where restating the scope would fix it without altering the thesis.
what_triggers_fatal: The central thesis is internally contradicted by the paper's own results or depends on a circular argument.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
