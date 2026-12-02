## Contract Paraphrase

D1 (methodology_rigor). From a domain-accuracy standpoint, this dimension asks whether the experimental design, data handling, statistics and reproducibility material would satisfy a reviewer who trains and samples generative models for a living: seeds, sample counts, uncertainty, released checkpoints and code. It is owned by the methodology seat; I will only note domain-specific design concerns that bear on it and will not score it.

D2 (domain_accuracy). This is my dimension. It asks whether the paper's claims are consistent with current evidence on memorisation and generalisation in diffusion and flow-matching models, whether prior work (closed-form and empirical-score analyses, critical-window and speciation-time theory, hybrid samplers, copy-detection studies) is represented correctly, whether quoted numbers and pinpoint references from cited works are accurate and verifiable, and whether domain terminology (score, denoiser, preconditioning, flow-matching objective, nearest-neighbour copy criteria) is used correctly.

D3 (argumentative_coherence). This asks whether the central thesis holds together and whether the evidence actually supports the headline claims without equivocation or overreach. Owned by the devil's advocate and methodology seats; I may flag domain-driven gaps in the argument but will not score it.

D4 (cross_disciplinary_relevance). This asks whether definitions and implications are legible to readers in adjacent areas (privacy, statistical physics, learning theory) and whether interdisciplinary claims are backed. Owned by the perspective seat; not scored by me.

D5 (writing_and_structure). This asks whether the manuscript is well organised, clearly written, has informative figures and tables, and follows the venue's conventions including page limits. Owned by the editor seat; not scored by me.

D6 (venue_fit_and_contribution). This asks whether the work fits the target venue and offers an original, significant contribution for its readership. Owned by the editor seat; my novelty and positioning analysis will inform it, but I will not score it.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: Correct and complete positioning against closest prior work on memorisation, critical times, hybrid exact-to-network samplers and copy detection; accurate paraphrase of cited results and numbers; verifiable existence of cited preprints; correct use of diffusion and flow-matching terminology; domain-plausible choice of testbed, reference field and copy criterion.
what_triggers_block: A headline novelty claim that is already established by uncited or mischaracterised close prior work, or multiple quoted numbers or pinpoint references from cited works that are inaccurate or unverifiable, requiring substantive repositioning before acceptance.
what_triggers_warn: Isolated citation imprecision, missing but non-central related work, terminology or framing that overstates scope (for example a framework label not matched by the models actually studied), or domain-implausible design choices that are acknowledged but not fully defended.
what_triggers_fatal: The core empirical claim is contradicted by established domain evidence, or central cited support is fabricated or misrepresented such that the contribution cannot stand even after revision.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
