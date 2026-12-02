## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by methodology). For a theory paper read from the methodology seat, rigor means that each stated result follows from hypotheses that are written down and checkable; that proofs use the analytic tools they cite within those tools' conditions (well-posedness, regularity, diffeomorphism and measure arguments, persistence or invariant-manifold constructions); that statements labelled as theorems are kept apart from heuristic or formal derivations; and that any numerical evidence is computed with procedures whose precision, stopping rules and failure modes are reported well enough to be reproduced and to tell what the numbers can and cannot certify.

D2 (domain_accuracy, mandatory, owned by domain). Claims about the field, prior results and terminology must match the current literature, and results the paper imports from earlier work must be represented faithfully. I do not score this dimension; I note only where an imported result carries a proof step that my methodology review depends on.

D3 (argumentative_coherence, mandatory, owned by devil's advocate, methodology eligible). The central thesis must be internally consistent, and the scope stated in the abstract, introduction and main-text theorem summaries must not go beyond what the formal statements and proofs deliver. From my seat this means checking that informal summaries keep the hypotheses (genericity, nondegeneracy, limits versus uniform bounds, threshold versus strictly-above-threshold cases) that the theorems need, and that numerical illustrations are not presented as proving more than the theorems do.

D4 (cross_disciplinary_relevance, high, owned by perspective). Definitions, framing and implications should be understandable to readers in adjacent fields, and claims that reach into other fields need support. Outside my scoring role.

D5 (writing_and_structure, normal, owned by the editor seat). Organisation, clarity, figures and tables, and adherence to the venue's conventions and page limit. Outside my scoring role, though I may report where structure hides hypotheses that a main-text reader needs.

D6 (venue_fit_and_contribution, mandatory, owned by the editor seat). Whether the work fits the venue and makes an original, significant contribution for its readership. Outside my scoring role.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Complete and checkable hypotheses for every theorem; correct use of well-posedness, change-of-variables, measure-zero and persistence or invariant-manifold arguments within their conditions; clear separation of theorems from formal or heuristic laws; numerical procedures with stated precision, stopping rules, tolerance choices and an honest account of what floating-point integration can certify; enough detail to reproduce computations.
what_triggers_block: A gap in a proof of a headline theorem that cannot be closed by a short local fix as written, such as a missing uniformity estimate, an unjustified limit interchange, or a measure-zero or diffeomorphism step used outside its hypotheses, or numerical evidence presented as verifying a claim it cannot reach.
what_triggers_warn: Hypotheses that are present but scattered or implicit, proof steps that are correct but compressed enough that a careful referee must reconstruct them, or numerical procedures whose limitations (precision, step size, detection only through rounding) are under-reported though not misleading.
what_triggers_fatal: A central theorem is false as stated or its proof rests on an argument that fails in a way no revision within the stated framework can repair, so the main contribution does not stand.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Agreement between abstract, introduction and main-text summaries on one side and the formal theorem statements on the other, including genericity and nondegeneracy conditions, threshold edge cases, limit statements versus uniform bounds, and the distinction between proved results and formal predictions or numerical illustrations.
what_triggers_block: A headline claim in the main text that is materially stronger than any proved statement, so that a reader relying on the main text alone would accept a result that the paper does not establish.
what_triggers_warn: Main-text phrasing that drops a hypothesis or blurs proved versus formal status in a way the appendix corrects, without changing the core claim.
what_triggers_fatal: The central thesis contradicts the paper's own formal results or is internally inconsistent across sections in a way that removes the stated contribution.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
