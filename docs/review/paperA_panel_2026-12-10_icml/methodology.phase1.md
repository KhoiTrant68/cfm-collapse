## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by this seat). For a submission whose metadata places it in the mathematical theory of generative-model dynamics, I read "study design, data handling, statistical reporting and reproducibility" through the theoretical-paper edge case: the method is the mathematics. Rigor here means that every object a theorem quantifies over is defined before use and precisely enough to support the statement; that each hypothesis is stated where it is invoked and is what the proof actually consumes; that proofs, or the sketches that stand in for them, are complete in the sense that a competent reader can check each step and identify each external result relied on; that asymptotic and remainder estimates are uniform in the variables the conclusions need; and that any numerical evidence about the exact mathematical objects is labelled by its epistemic status (proved, interval-certified, a posteriori floating-point bound, formal asymptotics, or finite-time proxy), with checks that cannot fail by construction kept apart from checks that could. Reproducibility for this paper type means that stated constants, certificates and computations can be re-derived or re-run from what the paper gives.

D2 (domain_accuracy, mandatory, owned by the domain seat). This dimension asks whether the paper's statements about prior results and the domain's current state of knowledge are correct, whether cited theorems are represented faithfully, and whether terminology is used in its accepted sense. From a methodology angle it matters because a misquoted external lemma can silently break a proof that relies on it, but scoring it is outside this seat's remit.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate, eligible for this seat). This dimension asks whether the central thesis holds together: whether the headline claims in the abstract and introduction are exactly what the theorems deliver, with the same quantifiers and the same scope, and whether no step in the narrative overreaches the formal results. For a mathematical paper I read this as the alignment between informal claims and formal statements, the consistent use of "every", "almost every" and "with positive probability", and the absence of circular dependencies between results.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat). This dimension asks whether readers from adjacent fields can follow the framing and definitions and whether claims that reach across fields are substantiated. A methodologist notes it only where an imprecise definition would also mislead an outside reader; scoring belongs to the perspective seat.

D5 (writing_and_structure, normal, owned by the journal-fit seat). This dimension covers organisation, clarity, figures, tables and venue conventions, including page limits and where material lives between main text and appendix. It bears on methodology only insofar as the placement of proofs affects whether the main text alone carries its claims; it is not scored here.

D6 (venue_fit_and_contribution, mandatory, owned by the journal-fit seat). This dimension asks whether the work fits the target venue and makes an original and significant contribution for that audience. It is not scored by this seat, though the strength of the results as mathematics is an input the journal-fit seat may weigh.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Precise definitions of every quantified object; hypotheses stated where invoked and matched to proof needs; counterexamples showing necessity; complete proofs or sketches that name every step and cited result; uniformity of o(1) and remainder terms in the variables the conclusions use; regularity of flow maps used to transport null sets; correct handling of critical and degenerate cases; every numerical claim about exact objects labelled by its proof status, with checks that cannot fail separated from checks that can; constants and computations re-derivable from what is given.
what_triggers_block: A headline theorem whose proof as given has a gap that is not closed elsewhere in the submission and cannot be closed by a routine argument, or a theorem whose stated hypotheses do not imply its conclusion, or a numerical claim presented as a proof of a property of the exact object when it is only a floating-point or finite-time proxy and the headline depends on it.
what_triggers_warn: Repairable defects that leave the core results standing: an undefined or ambiguously defined object, a hypothesis used but not stated where invoked, a uniformity claim asserted without the estimate that justifies it, a sketch that omits a step a reader must verify, a quantifier mismatch between statement and proof, or a numerical check whose epistemic status is mislabelled or not separated from tautological checks.
what_triggers_fatal: The central mathematical claim of the paper is false, as shown by a counterexample within the stated hypotheses or by a proof error that no reasonable revision of the stated assumptions can repair, so the contribution cannot stand in any revised form.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Exact correspondence between informal claims in the abstract, introduction and conclusion and the formal theorem statements, including quantifiers, measure qualifiers and scope; consistent use of terms across sections; no circular dependence among results; limitations and negative results reported where the positive claims are made; empirical illustrations not used to stand in for unproved general claims.
what_triggers_block: A headline claim in the abstract or introduction that the formal results do not support, such as an "every" claim backed only by an "almost every" or "positive probability" theorem, or a general claim supported only by examples or proxies, where the mismatch changes what the paper contributes.
what_triggers_warn: Local inconsistencies that do not change the contribution: a quantifier or scope stated more loosely in prose than in the theorem, terminology used in two senses, a limitation disclosed only in the appendix, or a dependency between results that is correct but hard to trace.
what_triggers_fatal: The paper's central thesis is internally contradictory, with two of its own formal results or a formal result and its headline claim asserting incompatible conclusions that cannot be reconciled by restating scope.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
