contract_role: domain

## Dimension Scores

### D1: methodology_rigor

score: not_assessed

### D2: domain_accuracy

score: warn
trigger: "closely related prior results are cited but the difference from them is under-explained"

### D3: argumentative_coherence

score: not_assessed

### D4: cross_disciplinary_relevance

score: not_assessed

### D5: writing_and_structure

score: not_assessed

### D6: venue_fit_and_contribution

score: not_assessed

## Review Body

Reviewer identity: Peer Reviewer 2 (domain), a researcher on memorisation and generalisation in diffusion models (Bonnaire et al. 2025, Kadkhodaie et al. 2024, Biroli et al. 2024, Somepalli et al. 2023, Carlini et al. 2023) who also knows the critical-window and late-landing literature (Li and Chen 2024). Review focus: (1) novelty against critical windows and speciation/collapse times; (2) whether citations state the cited works' hypotheses correctly; (3) whether the companion relation with the theory paper is clear and non-overlapping. I did not check proof details; that is outside my competence for this card. criteria_binding_unavailable: I make no venue-fit claim.

Summary assessment. The paper asks which property of a learned field's error decides whether a trajectory lands on a training image, gives a relative-error landing condition, and runs net-to-exact and exact-to-net denoiser swaps on class-conditional CIFAR-10 EDM models. From the domain side the citation work is mostly careful and better than usual: the two restored qualifiers (Li and Chen's perfect score and strongly log-concave mixtures; Kim et al.'s Bayes-optimal predictions) are now stated correctly, and the mapping of the first decision to Biroli et al.'s collapse time rather than to speciation is right for class-conditional models. The main domain problems are elsewhere. The closest hybrid-sampler results (Bertrand et al. 2025; Liu et al. 2026) report copying from exact-first switches much earlier than this paper's public model lands, and the manuscript presents them as agreeing rather than reconciling the gap. The "chosen early, landed late" headline is partly a renaming of a two-stage picture that is already in the literature (collapse time, navigation/refinement, a terminal singularity); what is new is narrower and should be said so. The division of labour with the anonymous companion paper is stated in one sentence and seems to overlap. D2 is warn, not block: no central claim rests on a misstated theorem, and the new part (a trained network commits to an exact-field basin and still fails to land) is real and distinct.

### S1: Correct mapping of the first decision to collapse, not speciation

The manuscript does not equate its early decision with speciation. It says that for class-conditional models the image choice corresponds to Biroli et al.'s collapse time, and it states exactly where the trained network departs from the exact-score picture. Appendix D also links the measured choice level to the concentration of the exact posterior at noised test and training points, which is an operational counterpart of the excess-entropy definition. This is the right comparison and it isolates what is new: collapse without landing.
**Evidence Anchor**: text: §2 Two times "In the exact-score picture a collapsed trajectory reaches its image;"

### S2: Restored qualifiers on critical-window and CFG results are now accurate

Li and Chen (2024) are cited with their perfect-score and strongly-log-concave-mixture assumptions, which is how their critical-window bounds are stated. Kim et al. (2026) are cited with the Bayes-optimal assumption on the prompted prediction. Both qualifiers matter, because neither result is directly about trained networks, which is exactly this paper's setting. Version-pinned theorem numbers (Liu and Zuazua; Wan et al. Theorem 5.3; Baptista et al. Theorem 6.4) are a further good practice.
**Evidence Anchor**: text: §2 Two times "for mixtures of strongly log-concave densities"

### S3: Honest scope on detection

The paper says plainly that the relative error is not a better memorisation detector than the nearest-image distance of the denoiser output, and Table 4 supports this. In a literature with many proposed memorisation detectors (Wen et al. 2024; Jaziri et al. 2026; Verma et al. 2026), this restraint is accurate and helps place the contribution as a mechanism rather than a detector.
**Evidence Anchor**: text: §1 "We do not claim a better detector of memorisation."

### S4: Standard copy criterion

The on-atom/off-atom rule (nearest-to-second-nearest distance ratio below 1/3) follows the criterion used by Yoon et al. (2023) and others on CIFAR-10, so the copy rates are comparable with prior memorisation studies.
**Evidence Anchor**: text: §5.2 Measurement protocol "less than 1/3 of that to the second nearest"

### W1: Closest hybrid-sampler results conflict quantitatively with the reported landing level, and are presented as agreement

**Problem**: Bertrand et al. (2025) run the exact field first and the network after (the exact-to-net direction) and report that the sampler no longer generalises once the switch is at tau of 0.3 or later. Liu et al. (2026) report that a switch after t = 0.2 gives near-copies. In this paper's Table 1, the public model handed the exact field's state at s = 2 (t = 0.33) still ends off-atom for every sample, and lands half only at s = 0.5 (t = 0.67). The related-work paragraph instead compares Bertrand et al.'s time with this paper's image-choice level ("close to when Bertrand et al. find the image determined"). But Bertrand's experiment is exact-first, so it measures landing, not choice, and on landing the two papers differ by roughly t = 0.3 against t = 0.67. The Liu et al. comparison is likewise phrased as agreement ("in what Liu et al. call the refinement stage") without noting that their copying switch is much earlier.
**Evidence Anchor**: text: §2 Hybrid samplers "of samples in either direction, close" ... "the image determined"
**Why it matters**: The claim that landing is decided late, by the late field, is the paper's main empirical message. The two closest prior interventions of the same type locate the copy transition much earlier. Possible reasons include a stricter off-atom criterion here (ratio 1/3 against visual or SSCD-style resemblance), flow-matching against EDM parameterisation, latent-space against pixel-space schedules, and dataset size. Until these are worked out, a reader cannot tell whether "landed late" is a property of trained networks or of this criterion and model.
**Suggestion**: State what each prior experiment measures (exact-first means landing). Put their switch times on this paper's t = 1/(1+s) axis, and discuss the discrepancy explicitly. If possible, recompute the exact-to-net landing share under a looser resemblance criterion, so that the comparison with Bertrand et al. and Liu et al. is like for like.
**Severity**: Major
**Confidence**: 4 — core expertise: hybrid exact/learned samplers and memorisation criteria

### W2: "Chosen early, landed late" is partly a renaming of a known two-stage picture; the new part is narrower than the title suggests

**Problem**: The title and the two contribution bullets present a two-time structure as the finding. That structure is already established in several forms: collapse of the exact score at a characteristic time (Biroli et al. 2024), navigation followed by refinement in oracle-velocity hybrids (Liu et al. 2026), generalisation traced to the network's failure to fit the closed-form velocity near t = 1 (Bertrand et al. 2025), memorisation traced to the terminal singularity (Li et al. 2026b), and a middle band of memorisation risk between two calm ends (Dodson et al. 2026). Section 2 cites all of these, but the abstract, contributions and conclusion never say which part of "two decisions at different times" is known. The part I find new is narrower and worth stating: (a) the net-to-exact direction shows that a trained, non-memorising network already sits in the exact field's basin of a specific image by sigma near 1, and (b) it then fails to contract onto that image, so collapse in Biroli et al.'s sense does not imply landing for trained networks. The relative-error landing condition is also new as a per-trajectory statement.
**Evidence Anchor**: text: §1 Contributions "The image is chosen early (Section 5.3)." ... "Landing is decided late"
**Why it matters**: Readers who know the critical-window and speciation/collapse literature will read the title as a restatement unless the delta is spelled out. That is unfair to the real contribution and invites a novelty objection.
**Suggestion**: In the abstract and contributions, say explicitly that a separation between an early commitment and a late refinement is known (cite Biroli et al. 2024 and Liu et al. 2026). Then state the delta: commitment to an exact-field basin without landing in trained networks, shown by the network-first swap, plus a relative rather than absolute condition for landing. Consider a subtitle or contribution wording that names "collapse without landing".
**Severity**: Major
**Confidence**: 4 — core expertise: speciation/collapse times and critical windows

### W3: The companion relation is stated in one sentence, and the content appears to overlap

**Problem**: The only delineation is that the companion studies which changes of an exact conditional field keep endpoints on the training set, while "here the exact field is only the reference". But this manuscript also develops the label-noise exact field (Proposition 3.2, Theorem 3.3 and the label-noise weights of Figure 4a), a positive-bandwidth transfer bound (Theorem 4.2(b)), hard-conditioning loss results (Proposition A.2), hard-conditioning collapse of trained networks (Section 5.1, a listed contribution), and CIFAR-10 U-Nets retrained with label noise h = 4 and 6 (Appendix C). Label noise and hard conditioning are the companion's stated topic. In addition, the claim used to interpret Section 5.1, that a network with integrable Lipschitz constant has an atomless endpoint law, is attributed to the companion. That is a regularity result about learned fields, which falls outside the companion's stated scope, and reviewers cannot see it.
**Evidence Anchor**: text: §2 "here the exact" ... "is only the reference"
**Why it matters**: Without a clear statement of which results appear in both submissions, reviewers cannot judge originality, and venues with dual-submission rules may treat the overlap as a problem. The material on hard conditioning and label noise also dilutes this paper's EDM message, since its EDM models use non-identifying class labels to which Theorem 4.2(a) does not apply.
**Suggestion**: Add a short paragraph or table listing which results are shared, which are only here and which are only in the companion. Restate the atomless-flow lemma with a proof sketch, or supply the companion as anonymous supplementary material. Consider moving the hard-conditioning and label-noise material (Section 5.1, Theorem 4.2(b), Appendix C label-noise U-Nets) to the companion, or justify why it belongs here.
**Severity**: Major
**Confidence**: 3 — domain expertise on positioning; the companion text was not available to me

### W4: Bonnaire et al. (2025) is invoked beyond its hypotheses

**Problem**: Bonnaire et al. show, for unconditional training on n samples at fixed architecture, that the generalisation time is roughly independent of n while the memorisation time grows linearly with n. The manuscript cites them as "in line with our late collapse (Section 5.1)". But Section 5.1 is hard conditioning, with one training example per label and a singular target, which is a different regime from the one Bonnaire et al. analyse. The linear scaling and the n-independence of the generalisation time, the precise content of their result, are not stated.
**Evidence Anchor**: text: §2 Two times "with our late collapse (Section 5.1)"
**Why it matters**: It suggests support from a result whose hypotheses do not cover the setting.
**Suggestion**: State Bonnaire et al.'s two-time-scale result with its scaling and setting. Keep the agreement claim for the EDM subset models (500 against 50000 images), and drop or qualify it for hard-conditioning collapse.
**Severity**: Minor
**Confidence**: 4 — core expertise: training-time scaling of memorisation

### W5: Biroli et al. (2024) cited without its asymptotic regime; one empirical attribution needs checking

**Problem**: The speciation and collapse times of Biroli et al. are derived in a high-dimensional limit, with dimension and number of samples growing together (log N proportional to d). The manuscript states only "for the exact empirical score". I could not verify from memory that Biroli et al. measure the collapse time on DDPM U-Nets with 200 or 2000 training images, as the manuscript says. If that experiment uses the empirical score, or different sample sizes, the sentence misattributes it.
**Evidence Anchor**: text: §2 Two times "For the exact empirical score, Biroli et al. (2024) derive a speciation time"
**Why it matters**: The asymptotic qualifier limits how directly the collapse time transfers to N = 500 to 5000 per class at d = 3072. The paper's operational counterpart in Appendix D is reasonable, but the reader should know that it is an analogue.
**Suggestion**: Add the regime qualifier. Check the U-Net sample sizes against the published version and cite the figure or section.
**Severity**: Minor
**Confidence**: 3 — core expertise, but I did not re-read the cited paper

### W6: Missing work on when commitments are made along the reverse process

**Problem**: The paper's "choice" measurement is an intervention at a noise level. Closely related protocols and results are not cited: forward-backward (noise and regenerate) experiments that locate a class/feature phase transition (Sclocchi, Favero and Wyart, on hierarchical data); follow-up critical-window theory beyond mixtures of log-concave densities (Li and Chen's later work on feature localisation); step-wise attribution of which training data influence which denoising steps (Georgiev et al., "The journey, not the destination"); geometric memorisation along the reverse process (Achilli et al.); and the associative-memory reading of memorisation basins (Ambrogioni 2023, beyond Pham et al. 2025).
**Evidence Anchor**: absence: §2 Related work and References — expected forward-backward noise-and-regenerate experiments and later critical-window and step-attribution works; checked §1, §2, §5.3, §7, Appendix D and the reference list
**Why it matters**: These works ask the same "when is it decided" question with different interventions. Citing them sharpens the claim that the network-first exact-field swap is new, which I believe remains true.
**Suggestion**: Add a sentence or two to "Two times" and "Hybrid samplers" that places the net-to-exact swap among forward-backward and step-attribution protocols.
**Severity**: Minor
**Confidence**: 3 — core expertise; exact citation details to be checked by the authors

### W7: "The image a trajectory is headed for" means the exact field's basin, which can mislead memorisation readers

**Problem**: On the public model the network's own endpoint is nearly equidistant from its two nearest training images (median d1/d2 of 0.977). So the "image chosen" is the exact field's basin at the switch, not an image the sample approaches. Section 5.3 says so, but the abstract's wording ("Which training image a trajectory is headed for") and the conclusion read, in this literature, as approach toward a copy.
**Evidence Anchor**: text: §5.3 "So =L does not mean that the network"
**Why it matters**: In memorisation work, "headed for a training image" suggests partial copying. Here it does not.
**Suggestion**: In the abstract, say "lies in the exact field's basin of" (or similar) the first time the choice is stated.
**Severity**: Minor
**Confidence**: 4 — core expertise: memorisation terminology

Questions for authors. (1) Which off-atom criterion and which time convention would make your exact-to-net curve comparable with Bertrand et al.'s tau of 0.3 and Liu et al.'s t = 0.2, and does the gap persist? (2) Which results in Sections 3, 4.2, 5.1 and Appendix C also appear in the companion submission? (3) Does the network-first swap's choice level move with training-set size in the way Bonnaire et al.'s memorisation time would predict? The planned experiment (vi) seems to be the place to test this.
