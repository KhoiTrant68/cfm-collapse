## Contract Paraphrase

D1 (methodology_rigor): From a domain-accuracy vantage, this dimension asks whether the experimental design, data handling, statistical reporting and reproducibility affordances would satisfy a careful referee in the empirical study of generative diffusion models. It is owned by the methodology seat; I will not score it, but I note that domain claims can only be as reliable as the measurements beneath them.

D2 (domain_accuracy): This is the dimension I own. It asks whether the claims agree with current evidence in the diffusion and flow-matching literature, whether prior work (theoretical and empirical) is represented faithfully and credited where credit is due, and whether field-specific terminology, parameterisations, theorems and reported results are stated without factual error. It includes whether a stated novelty actually is novel relative to the closest prior work, and whether any formal results are correctly stated with hypotheses that the studied objects plausibly satisfy.

D3 (argumentative_coherence): This dimension asks whether the central thesis hangs together internally, whether the evidence presented actually supports the conclusions drawn, and whether any fallacy or logical gap undermines the main argument. It belongs to the devil's-advocate and methodology seats; I do not score it.

D4 (cross_disciplinary_relevance): This dimension asks whether framing, definitions and implications are legible to readers in neighbouring fields and whether any interdisciplinary claims are substantiated. It belongs to the perspective seat; I do not score it.

D5 (writing_and_structure): This dimension concerns organisation, clarity of exposition, the quality of figures and tables, and adherence to the conventions of the venue, including its page budget. It belongs to the journal-fit seat; I do not score it.

D6 (venue_fit_and_contribution): This dimension asks whether the work suits the configured venue and makes an original and significant contribution for that readership. It belongs to the journal-fit seat; I do not score it, though my domain-novelty assessment under D2 is an input the synthesizer may weigh.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: Faithful representation of the closest prior work on memorisation timing, speciation and collapse times, closed-form denoisers, and inductive-bias accounts; an accurate novelty delta; correct statements and proofs of formal results with hypotheses that trained networks plausibly meet; correct use of parameterisation and sampler terminology; interpretations that separate network-specific mechanism from data-geometry effects.
what_triggers_block: A central novelty claim is already established by cited or uncited closest prior work without acknowledgement, or a formal result used to support the main claims is misstated, has a substantive gap in its proof, or rests on hypotheses that the studied networks demonstrably do not satisfy.
what_triggers_warn: Prior work is cited but its relation to the contribution is understated or imprecise, an important closely related reference is missing, a formal result is correct but its role or hypotheses are oversold relative to what is tested, or a headline interpretation has a plausible simpler domain explanation that is not ruled out.
what_triggers_fatal: The core empirical or theoretical contribution is shown to be a restatement of an existing published result, or a factual error in the domain claims invalidates the main conclusion and cannot be repaired without new work that changes the thesis.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
