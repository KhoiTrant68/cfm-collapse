## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat): the study's design, the handling of any data, the reporting of numerical evidence and the means a reader has to reproduce the work must reach what a top machine-learning venue expects. From my cross-disciplinary seat this matters because claims about generative models that practitioners might act on need to be reproducible before an auditor could rely on them; I do not score it.

D2 (domain_accuracy, mandatory, owned by the domain seat): the claims must agree with current evidence in the field, prior work must be described correctly, and domain terms and cited results must be stated without factual error. Seen from privacy and copyright research, this includes whether adjacent empirical work on memorisation is represented faithfully, but the score belongs to the domain seat.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate, also open to methodology): the central thesis must be internally consistent, the evidence must actually carry the claims, and no reasoning error may undercut the main argument. A practical reader cares that conclusions drawn for deployment follow from what is proved, but scoring this belongs to other seats.

D4 (cross_disciplinary_relevance, high priority, owned by my seat): the framing, definitions and stated implications must be understandable to readers from neighbouring fields, and any claim that reaches into another discipline must be backed by what the work actually establishes. For a researcher in data privacy, copyright and memorisation auditing, this means asking whether the paper's stated relevance to copy risk, privacy, auditing or deployment is earned, whether its diagnostics can be applied by someone outside the theory community, and whether the gap between idealised results and real trained systems is stated plainly.

D5 (writing_and_structure, normal, owned by the journal-fit seat): organisation, clarity, figure and table quality, and adherence to venue conventions, including fitting the main text into the page limit of a conference. I note readability issues only as they affect adjacent-field readers; I do not score it.

D6 (venue_fit_and_contribution, mandatory, owned by the journal-fit seat): the work must suit the intended venue and make an original and significant contribution for that audience. I do not score it and make no claim about any single venue.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: Whether claims of relevance to memorisation, copyright, privacy or auditing are matched by what is formally proved and empirically shown; whether the proposed diagnostics or conditions can be computed or approximated on a trained model with stated cost and inputs; whether a deployer or auditor is told what to do with them; whether the limitations section states plainly that idealised-field results may not transfer to trained networks; whether core definitions are explained so that a privacy or copyright researcher can follow them; whether adjacent literature on extraction, memorisation measurement, attribution and private training is connected.
what_triggers_block: Headline framing (title, abstract or introduction) presents the results as a usable rule for copy risk, privacy protection or legal compliance in deployed models while the formal results hold only for an idealised object and no evidence or explicit caveat bridges to trained models, so that an adjacent-field reader would be materially misled about practical safety.
what_triggers_warn: Practical relevance is asserted but under-supported: diagnostics lack a recipe or cost for real models, the trained-model gap is acknowledged only in passing or outside the main text, key terms are opaque to adjacent-field readers, or obvious connections to memorisation-audit and privacy literature are missing, without the framing becoming misleading.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
