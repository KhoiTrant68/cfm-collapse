## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat). I read this as asking whether the study design, the handling of data, the statistical reporting and the reproducibility affordances reach the bar a reviewer in this field would apply. From a privacy-measurement standpoint the part of this I care about is whether any empirical instrument that counts copies or near-copies is calibrated, reported with honest intervals and documented well enough to rerun; but the score for this dimension belongs to the methodology seat and I will not vote on it.

D2 (domain_accuracy, mandatory, owned by the domain seat). This asks whether the claims agree with current evidence in the home field, whether prior work is represented correctly and whether domain terminology and results are stated without factual error. My adjacent-field interest is that the memorisation, extraction and replication literature is described accurately when it is invoked, but the judgement on the theory and its precedence is the domain seat's and I will not score it.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate, also open to the methodology seat). This asks whether the central thesis holds together, whether the evidence actually supports the claims made and whether any fallacy undermines the main argument. I will note where a practical claim seems to outrun its support, as input for others, but I am not eligible to score this dimension.

D4 (cross_disciplinary_relevance, high priority, mine). This asks whether the framing, definitions and implications can be read correctly by people in neighbouring fields, and whether any claim that reaches into another discipline is backed up. For me the neighbouring field is privacy and security of generative models: I will check whether terms such as memorisation, copying, leakage or replication are defined in a way a privacy researcher, data holder or auditor would recognise; whether the text draws conclusions about harm, guarantees, attacks, audits or mitigations that its results and its measurements actually license; whether the threat model and deployment assumptions behind any such conclusion are made explicit; and whether the work is positioned against the relevant security literature.

D5 (writing_and_structure, normal, owned by the journal-fit seat). This asks whether the manuscript is organised and written clearly, whether figures and tables do their job and whether venue format conventions are respected. I may mention presentation problems that would mislead a reader from my field, but the score is not mine.

D6 (venue_fit_and_contribution, mandatory, owned by the journal-fit seat). This asks whether the submission suits the configured venue and makes an original and significant contribution for its readers. I will not score it; at most my review may say whether the privacy-facing contribution adds to or distracts from the paper's case.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: Whether memorisation, copying, leakage, novelty and off-support notions are defined so that privacy, security and auditing readers interpret them correctly; whether any statement aimed at data holders, auditors, adversaries or mitigation designers is supported by the formal results and by measurements whose thresholds, calibration and intervals answer the stated question; whether threat models and deployment assumptions such as duplicated records, per-record versus shared conditioning labels and unknown deployed parameters are stated; and whether the relevant extraction, membership-inference, replication-audit and private-training literature is engaged.
what_triggers_block: An adjacent-field claim that the evidence cannot support and that would materially mislead readers in that field, for example text that reads as a privacy guarantee or as a practical extraction or attack recipe without the formal or empirical basis for it, or a replication measurement whose instrument does not measure the quantity the conclusion is stated about, such that the cross-disciplinary contribution cannot stand without substantial rewriting or new measurement.
what_triggers_warn: Cross-disciplinary framing that is broadly supportable but imprecise, such as undefined or field-inconsistent use of leakage or copying terms, implicit threat models or deployment assumptions, missing caveats on what audit or mitigation conclusions transfer to deployed systems, measurement thresholds or intervals that are only partly justified, or thin engagement with the security and privacy literature, each fixable by targeted rewriting or added caveats without new results.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
