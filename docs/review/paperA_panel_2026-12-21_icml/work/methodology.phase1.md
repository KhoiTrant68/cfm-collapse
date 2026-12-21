## Contract Paraphrase

D1 (methodology_rigor), from a methodology standpoint: I will ask whether the way the work establishes its results is sound enough for a top machine-learning venue. For a theory-led submission this covers whether assumptions are stated before they are used, whether proofs or derivations are complete enough to be checked, and whether any empirical component uses a design that can actually test the stated claims. It also covers how numbers are reported (number of seeds or runs, dispersion, how metrics are computed, what baselines and controls exist) and whether a reader could rerun the work from what is disclosed.

D2 (domain_accuracy): this dimension asks whether the submission's statements about its field are correct and current, whether earlier work is described fairly, and whether technical vocabulary and cited results are used without factual error. It is owned by the domain seat; I note it only where a methodological weakness depends on a domain misstatement, and I do not score it.

D3 (argumentative_coherence), read through methodology: I will check that the central thesis does not contradict itself across sections, that each headline claim is carried by evidence or proof of matching strength and scope, and that no load-bearing premise is assumed silently. In particular I will look for gaps between what a theorem proves and what the prose says it proves, for regime or idealisation assumptions that the conclusions quietly drop, and for claims about who gains or loses from a method (for example which users, data owners or downstream settings) that rest on no argument.

D4 (cross_disciplinary_relevance): this asks whether readers from neighbouring areas can follow the framing, definitions and consequences, and whether any claims that reach into other fields are backed. It belongs to the perspective seat and I do not plan a score for it.

D5 (writing_and_structure): this concerns organisation, clarity, quality of figures and tables, and conformity to the venue's formatting conventions. It belongs to the editor seat; I record presentation problems only when they block verification of a method or result.

D6 (venue_fit_and_contribution): this asks whether the work suits the configured venue and offers a contribution that is new and substantial for its audience. It belongs to the editor seat and is outside my scoring plan.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Explicit and checkable assumptions for every formal result; proofs whose steps can be followed and whose edge cases are handled; experiments whose design isolates the effect being claimed, with seeds, dispersion or intervals, metric definitions, controls and ablations; enough implementation and data detail to reproduce each reported number.
what_triggers_block: A headline result relies on a proof step with a substantive gap, an unstated assumption, or an empirical design that cannot distinguish the claimed mechanism from an obvious alternative, and the gap is repairable within a revision.
what_triggers_warn: Reporting is incomplete but not misleading, such as single-seed numbers without spread, metrics or estimators described only loosely, missing hyperparameters, or minor proof steps left to the reader.
what_triggers_fatal: A core theorem is false as stated or its proof is unrecoverable, or a central empirical claim is contradicted by the submission's own reported numbers, so the main contribution cannot stand without a different paper.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Agreement between formal statements and their prose summaries; scope of each conclusion matched to the scope of its supporting theorem or experiment; consistency of definitions, notation and claims across main text and appendix; every premise a core claim needs being either proved, cited or flagged as an assumption, including premises about who benefits or bears cost.
what_triggers_block: A main claim is stated more broadly than its evidence allows, for instance extending an idealised or asymptotic result to practical settings without argument, or a load-bearing premise is left unsupported, while a narrower and correct version of the claim remains available.
what_triggers_warn: Local overstatement, inconsistent terminology or notation, or a secondary claim whose support is thin, none of which changes the central conclusion.
what_triggers_fatal: The central thesis contradicts itself or rests on circular or fallacious reasoning, so that no consistent reading of the submission supports its main conclusion.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
