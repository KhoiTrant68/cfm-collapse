## Contract Paraphrase

D1 (methodology_rigor). From a methodology seat, rigor for a theory-plus-experiments paper on generative flows means two things together: the stated theorems must be proved under hypotheses that are stated explicitly and that actually cover the cases the claims are applied to (including singular endpoints, boundary or tie events, and genericity assumptions), and the numerical and learned-model experiments must be designed so that they genuinely test those theorems, with solver settings, sample counts, seeds, variance reporting and code/configuration detail sufficient for an independent group to reproduce them.

D2 (domain_accuracy). This dimension asks whether the paper's claims agree with the current state of evidence in its field, whether prior results it builds on or contrasts with are described correctly, and whether technical terminology is used in its accepted sense. From a methodology perspective I note it only as context: misrepresenting a prior theorem can silently change which hypotheses a new proof inherits, but scoring it belongs to the domain seat.

D3 (argumentative_coherence). This dimension asks whether the central thesis holds together internally: whether the conclusions drawn are the ones the theorems and experiments license, whether scope statements in the abstract and conclusion match the scope of what was proved and run, and whether any step relies on an unstated leap (for example from almost-sure statements to statements about every trajectory a sampler can reach, or from small-dimension evidence to large-scale claims).

D4 (cross_disciplinary_relevance). This dimension asks whether readers from adjacent fields can follow the framing and definitions and whether claims about implications for neighbouring areas are substantiated. Methodologically, it matters that definitions are precise enough to be reused, but the score belongs to the perspective seat.

D5 (writing_and_structure). This dimension asks whether the manuscript is well organised, clearly written, uses figures and tables effectively and follows the conventions of the target venue type, including length constraints. From my seat, structure matters where it hides hypotheses or experimental details in places a reader cannot find them, but the score belongs to the editor seat.

D6 (venue_fit_and_contribution). This dimension asks whether the work fits the intended venue and makes an original and significant contribution for that readership. Methodology contributes indirectly, since an unsound core result cannot be a significant contribution, but the score belongs to the editor seat.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Explicit and complete theorem hypotheses covering singular endpoints and measure-zero tie events; proofs whose steps hold under those hypotheses; experiments that directly test the theorem statements with reported solver tolerances, step counts, sample sizes, seeds, dispersion measures and enough configuration detail to reproduce; learned-model experiments with appropriate controls and baselines.
what_triggers_block: A main theorem relies on an unstated or unverified hypothesis that fails in a case the paper applies it to, or a headline empirical claim rests on an experiment lacking the controls or reporting needed to support it, repairable by new proof work or new runs.
what_triggers_warn: Theorems are sound in substance but some hypotheses, boundary cases, or numerical protocol details (tolerances, seeds, variance, basin-estimation procedure) are under-specified or only partly reported, so reproduction or verification needs author clarification.
what_triggers_fatal: A central theorem is false as stated or its proof has an unrepairable gap, or the core experimental evidence is invalid by construction, so the main claim cannot be supported in any revision that keeps its scope.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Whether the abstract, introduction and conclusion claim only what the theorems prove and the experiments show; whether almost-sure or generic statements are not silently upgraded to all-trajectory statements; whether extrapolation from small-dimension or synthetic settings to large-scale data is flagged and scoped.
what_triggers_block: The central thesis as stated in the abstract or conclusion is materially broader than what the proofs and experiments support, requiring substantial rescoping or new evidence to reconcile.
what_triggers_warn: Some secondary claims or framing sentences overreach the evidence or blur the distinction between proven, conjectured and empirically observed statements, fixable by rewording and explicit scoping.
what_triggers_fatal: The core thesis contradicts the paper's own theorems or results, or depends on circular reasoning, so no coherent version of the main claim remains.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
