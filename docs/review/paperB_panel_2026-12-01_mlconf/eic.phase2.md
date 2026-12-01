contract_role: eic
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: warn
trigger: "The manuscript is organised for a long journal format"

### D6: venue_fit_and_contribution
score: block
trigger: "the general claim rests on too narrow a set of models, datasets or seeds to convince a conference reviewer"
block_class: repairable

## Review Body

Reviewer role: Journal-Fit Reviewer (area chair, generative models, empirical science of diffusion models). Target judged by general ICLR/ICML/NeurIPS standards; no single venue's CFP is assumed. I did not check the proofs in Appendices A and B (outside my focus).

Summary of the submission. The paper swaps the trained EDM denoiser for the exact empirical posterior mean partway through sampling, in both directions, on class-conditional CIFAR-10 models trained on 500, 1000 (undertrained), 2000 and 50000 images. The network-first direction (net→exact) shows which training image the network's state has "chosen"; the exact-first direction (exact→net) shows whether the network lands from a state it is handed. The headline is "chosen early, landed late": by sigma about 1 the image is fixed for most samples, while the public model, handed the exact field's state, lands half its samples only from sigma about 0.5. A per-trajectory landing condition (Theorem 4.1) is stated, and the authors say plainly that their measurements do not test it and that it is not a better detector than nearest-image distance.

Overall editorial view. The question is timely and in scope for the generative-models track, and the two-direction swap is a clean, interventional design that conference reviewers will like. The paper is also unusually honest about its own limits. But as a conference paper the contribution is thin relative to how it is framed. The novel empirical piece is the net→exact direction plus the observation that the public model fixes an image and does not reach it. That model-level claim rests in effect on one fully trained non-memorising model (the public checkpoint), one undertrained 1000-image model, one memorising model in the swaps, one dataset, one sampler and one latent seed. The memorising and non-memorising models also differ in training recipe, not only in training-set size. The theorem is explicitly untested and the detection angle is explicitly negative. A conference reviewer will ask why this generalises beyond EDM on CIFAR-10, and the manuscript's own planned-experiments list (v)-(viii) names exactly the runs that would answer that. My signal is major revision: the core idea survives, but D6 blocks until the breadth is added and the delta is sharpened, and the main text needs to shrink to half its length.

Answers to my three focus questions.
(1) Significance and Figure 1. The finding would interest the memorisation community if it held across models and datasets; at present it is a careful case study. Figure 1 is a schematic of the sampler, not the result. The figure that carries the message is Figure 6(b) (choice curve versus landing curve), which appears on page 12. In a 9-page version, a simplified Figure 6(b), with Figure 2 as the visual hook, should be Figure 1.
(2) Delta over hybrid samplers and collapse times. The paper states the delta clearly and modestly (Section 2, "Hybrid samplers"): exact→net is already in Bertrand et al. (2025) and Liu et al. (2026); an early decision and a late one are already in Biroli et al. (2024) and Raya and Ambrogioni (2023); the new parts are net→exact and the contrast with the exact-score picture, where a collapsed trajectory always lands. That is an honest statement, but it is a narrow delta. The net→exact endpoint is on-atom by construction, so only the "=L" readout carries information, and the 83% to 90% figure depends on the switch-placement convention (Table 12).
(3) Companion overlap. The disclosure paragraph at the end of Section 3 is specific and, as written, acceptable: the shared material is background (Propositions 3.1, 3.2, Theorem 3.3), and the theorems and experiments are said to be new. Conference dual-submission rules usually require the companion to be attached as anonymised supplementary material so reviewers can check this; the manuscript also points to the companion for one technical argument (Section 4). See W4.

Page budget. The main text runs to about 19 pages. My suggested 9-page cut: keep Section 1 (shortened), a compressed Section 2 focused on hybrid samplers and collapse times, Section 3 at half a page, the statement of Theorem 4.1 with Figure 3 or Figure 4 (not both), and Sections 5.2-5.3 with Tables 1-2 and Figure 6. Move Section 5.1 (EXP-1 and inpainting collapse, which is a different question), Theorem 4.2, Algorithm 2, the Heun certificate and most of Section 5.4 to the appendix, keeping one paragraph and Table 4's conclusion that the relative error is not a better detector. The paper still stands after this cut; arguably it reads better.

### S1: Interventional two-direction swap design
Running the same latents through net→exact and exact→net at a swept level separates which image is reached from whether it is reached, rather than inferring this from correlations along trajectories. This is the paper's main methodological asset for a conference audience.
**Evidence Anchor**: text: Section 5.3 "by intervention, not only by correlation"

### S2: Candid negative results and scoping
The paper reports that its field-error quantities do not beat the nearest-image distance as detectors, and that its measurements do not test the theorem. This candour will earn reviewer trust.
**Evidence Anchor**: table: Table 4

### S3: Specific overlap disclosure
The companion overlap is stated in a dedicated paragraph listing which results are shared and which are new.
**Evidence Anchor**: text: Section 3 "Overlap with the companion submission"

### S4: Reproducibility affordances
Every number is tied to named scripts in the supplementary code, which meets the conference reproducibility checklist well.
**Evidence Anchor**: text: Reproducibility statement "The anonymised supplementary code regenerates every number in the paper."

### W1: Model-level claim rests on too narrow an experimental base
**Problem**: The headline is a model-level claim ("at the level of a model, choosing a training image and landing on it are separate events"), but the evidence is one dataset (CIFAR-10), one architecture and sampler (EDM, deterministic 18-step Heun), one latent seed, and in the swaps three models, of which only one is a fully trained non-memorising model (the public checkpoint) and one is admitted to be undertrained. The balanced 2000-image model and the second 500-image model are left out of the swaps, and the window swaps cover only the public model.
**Evidence Anchor**: text: Section 6 "The EDM experiments use one dataset, three fully trained subset models (two seeds at 500 images"
**Why it matters**: Top ML conference reviewers will treat this as a single-setting case study. The paper's own planned experiments (iii), (v), (vi) and (viii) are precisely what is needed to make the claim general.
**Suggestion**: Before submission run at least the reverse swap on the 2000-image and second 500-image models, a fully trained 1000-image model, a second dataset (the CelebA-32 or ImageNet-64 option already planned), and a second sampler or a flow-matching model; report latent-seed variation for the clocks.
**Severity**: Major
**Confidence**: 5 — core expertise: empirical standards for diffusion memorisation papers at ML conferences

### W2: Narrow delta over hybrid samplers and collapse-time work
**Problem**: The authors concede that early and late decisions are already described by Biroli et al. (2024), Raya and Ambrogioni (2023), Bertrand et al. (2025), Liu et al. (2026) and Dodson et al. (2026). The new elements are the net→exact direction (whose endpoint is on-atom by construction, so only the nearest-image readout is informative) and an untested landing theorem. The third listed contribution, that small regression loss does not certify the endpoint, is close to known error-bound results the paper cites.
**Evidence Anchor**: text: Section 2 "What we add is narrower."
**Why it matters**: Significance is the main acceptance criterion at these venues; a narrow delta with an untested theorem and a negative detection result is likely to be judged incremental.
**Suggestion**: Sharpen the one claim that is new (a trained network fixes an image and does not reach it, unlike the exact-score collapse picture) and make it the paper. Either test a prediction derived from Theorem 4.1 (planned items (i)-(ii)) or present the theorem as supporting explanation rather than a headline contribution. Drop or move the loss-certification contribution to the appendix.
**Severity**: Major
**Confidence**: 4 — core expertise in the empirical literature; I did not verify the theorem's novelty against every cited proof

### W3: Memorising versus non-memorising contrast is confounded with training recipe
**Problem**: The reverse swap is used to "separate the two kinds of model", but the public model was trained for 200 Mimg with augmentation while the subset models used 10 Mimg without augmentation (and the 1000-image model 0.5 Mimg). The authors acknowledge this.
**Evidence Anchor**: text: Section 6 "not a contrast in training-set size alone"
**Why it matters**: The implication drawn in the Conclusion, that a model that does not memorise fails to land from a state a memorising model would complete, cannot be attributed to memorisation status rather than to training length or augmentation.
**Suggestion**: Add at least one non-memorising model trained with the subset recipe (for example a larger subset at 10 Mimg without augmentation), or the planned grid (vi) with seeds, so the contrast is within one recipe.
**Severity**: Major
**Confidence**: 4 — core expertise: EDM training regimes and memorisation scaling

### W4: Companion-paper reliance should be made reviewable
**Problem**: The overlap paragraph is good, but the manuscript defers one technical argument (absence of atoms for a bi-Lipschitz flow) to the companion, and the companion is cited only as an anonymous submission.
**Evidence Anchor**: text: Section 4 "the companion submission (Anonymous, 2026) gives the details"
**Why it matters**: Conference dual-submission policies generally require that overlapping concurrent submissions be disclosed and supplied to reviewers; a reviewer unable to see the companion cannot confirm the overlap statement.
**Suggestion**: Attach the anonymised companion as supplementary material, restate the deferred argument in a short appendix lemma, and keep the overlap paragraph in the 9-page version.
**Severity**: Minor
**Confidence**: 3 — general knowledge of conference dual-submission policies; no specific CFP was confirmed

### W5: Main text is about twice the conference limit and the headline result is not in Figure 1
**Problem**: The main text runs to about 19 pages, the opening figure is a sampler schematic, and the result figure (Figure 6) first appears on page 12. Section 5.1 answers a different question (collapse at hard conditioning) from the title's.
**Evidence Anchor**: figure: Figure 1 (page 2) versus Figure 6 (page 12)
**Why it matters**: Conference reviewers judge from the first two pages; the current layout hides the finding and will not fit the page limit.
**Suggestion**: Follow the cut outlined in the editorial view above: lead with Figure 2 and a simplified Figure 6(b), move Section 5.1, Theorem 4.2, Algorithm 2, the Heun certificate and most of Section 5.4 to the appendix.
**Severity**: Major
**Confidence**: 5 — core expertise: conference format and area-chair reading practice

### W6: Abstract headline numbers are hard to parse and convention-dependent
**Problem**: The abstract gives three overlapping percentages (at least 83%, 88% at the nominal level, at least 97% when not near-tied) and several hedges in one sentence; the 83% vs 88% difference comes from where the switch is placed.
**Evidence Anchor**: text: Abstract "on every model (88% with the switch at the nominal level)"
**Why it matters**: A conference abstract should give one clear number and one clear claim; the current phrasing reads as defensive.
**Suggestion**: State one convention-robust figure and the single qualitative claim; move the convention and near-tie breakdown to Section 5.3.
**Severity**: Minor
**Confidence**: 4 — editorial judgement on abstract clarity

### W7: Venue-format and LLM-disclosure items to fix before conference submission
**Problem**: The PDF still carries the TMLR header, and the LLM statement says a hypothesis added to Proposition B.2 has been checked only by model-based audits.
**Evidence Anchor**: text: Use of large language models "which so far has been checked only by model-based audits"
**Why it matters**: Conference reviewers and ACs will read an unverified proof step as a soundness risk; several venues now ask authors to confirm they have verified LLM-generated content.
**Suggestion**: Verify that step by hand before submission (or drop it from the main-text claims), and switch to the conference template.
**Severity**: Minor
**Confidence**: 3 — venue policy knowledge; proof content outside my focus
