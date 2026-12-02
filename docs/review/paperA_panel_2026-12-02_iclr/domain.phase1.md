## Contract Paraphrase

D1 (methodology_rigor). From a domain-accuracy standpoint, this dimension asks whether the study's design, the handling of data and runs, the reporting of statistics, and the materials offered for reproduction would satisfy a careful referee in generative-model theory. It is owned by the methodology seat; I do not score it, but I will flag any place where a design choice misrepresents how practitioners actually train or sample conditional generative models, since that bears on domain accuracy.

D2 (domain_accuracy). This is my dimension. It asks whether the claims agree with what is currently known about conditional flow matching and diffusion models, whether prior work (on memorisation, generalisation, closed-form or empirical-optimal scores, guidance and compositional sampling) is represented fully and fairly, whether novelty statements survive a check against that literature, and whether terminology and reported results are stated correctly. It also covers whether modelling idealisations are faithful to practice or, if not, whether their scope is stated honestly.

D3 (argumentative_coherence). This asks whether the central thesis hangs together: whether the evidence offered actually supports each claim, whether conclusions follow from the stated assumptions, and whether there are logical gaps or fallacies that would undermine the main argument. It is scored by the devil's-advocate and methodology seats; I will comment only where a domain misreading creates an incoherence.

D4 (cross_disciplinary_relevance). This asks whether definitions, framing and implications can be followed by readers from neighbouring areas (for example dynamical systems, statistics, or applied generative modelling), and whether claims that reach into those areas are substantiated. It belongs to the perspective seat.

D5 (writing_and_structure). This asks whether the manuscript is well organised, clearly written, with good figures and tables and adherence to the venue's conventions, including page limits. It belongs to the editor-in-chief seat.

D6 (venue_fit_and_contribution). This asks whether the work suits the configured venue and offers an original and significant contribution for its readers. It belongs to the editor-in-chief seat; my domain view on novelty will inform it through the D2 review body but I do not score it.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: Correct and complete positioning against work on memorisation and generalisation of score-based and flow models, closed-form or empirical-optimal velocity fields, guidance and compositional sampling; accurate characterisation of each cited prior result; novelty claims that survive a check against that literature; modelling idealisations that match how conditional models are trained and sampled in practice, with honest scope statements; correct use of field terminology; experimental readings of learned networks that are consistent with known properties of trained denoisers.
what_triggers_block: A headline novelty or priority claim is contradicted by existing published work that is omitted or mischaracterised, or a central claim about practice (how conditioning, guidance or composition is done) is stated incorrectly in a way that changes the paper's conclusions, with no scope restriction that rescues it.
what_triggers_warn: Relevant prior work is missing or characterised imprecisely, modelling choices depart from practice without a sufficiently explicit scope statement, or the reading of empirical results on trained models overstates what they show, while the core contributions remain correct and novel.
what_triggers_fatal: The core technical result is already established in prior work under the same assumptions, or rests on a factual error about the field's objects (the exact empirical field, guidance or composition rules) that invalidates the main theorem's relevance and cannot be fixed by revision.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
