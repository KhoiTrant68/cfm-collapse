## Contract Paraphrase

D1 (methodology_rigor). Seen from a practitioner who would reuse the measurements, this asks whether the experimental design, data handling, statistical reporting and released artefacts are solid enough that another group could rerun them and trust the numbers. It is owned by the methodology seat; I will read it only to know which measurements I can lean on when judging practical claims.

D2 (domain_accuracy). This asks whether statements about the field match current evidence, whether prior work on memorisation and copying in generative models is described correctly, and whether terms and reported results are used accurately. The domain seat owns it; I note only where a misdescription of privacy or copy-detection work would change a practical conclusion.

D3 (argumentative_coherence). This asks whether the central thesis holds together, whether the evidence actually supports what is claimed, and whether any reasoning step would collapse the argument. The devil's advocate and methodology seats are eligible; I do not score it.

D4 (cross_disciplinary_relevance). This is my dimension. It asks whether a reader from an adjacent field, here generative-model safety, privacy and copy detection, can follow the framing, definitions and implications, and whether claims that reach beyond the core setting (to mitigation, detection, deployment, larger or latent or text-conditioned models) are substantiated or clearly labelled as hypotheses. It also covers whether comparisons with practical baselines are fair and whether the paper states what its findings mean for a deployer.

D5 (writing_and_structure). This asks whether the manuscript is well organised, clearly written, with good figures and tables and conformance to venue conventions, including page limits. The editor seat owns it.

D6 (venue_fit_and_contribution). This asks whether the work fits the target readership and makes an original, significant contribution. The editor seat owns it; no confirmed venue is bound for this run.

## Scoring Plan

### D4: cross_disciplinary_relevance
dimension_id: D4
what_to_look_for: Definitions of copying and memorisation that a privacy or copy-detection reader can map onto established metrics; implications for mitigation, detection or deployment either supported by an experiment or explicitly labelled as hypotheses; an explicit scope statement on transfer to latent and text-conditioned diffusion; a fair comparison with a standard nearest-neighbour or retrieval-based copy detector under matched budgets and thresholds, with a plain statement of what the result means for practice.
what_triggers_block: The paper presents practical consequences (a usable mitigation, a detector, or safety guidance for deployed latent or text-to-image systems) as established findings when they are supported only by a small class-conditional pixel-space setting with no transfer experiment and no hypothesis label, so an adjacent-field reader would be misled about what has been shown.
what_triggers_warn: The practical implications are labelled as hypotheses but under-specified, the transfer gap to systems where copying matters is acknowledged only briefly, the detector comparison has an unclear or unmatched protocol, or key terms are defined in ways a privacy or copy-detection reader cannot connect to standard measures.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
