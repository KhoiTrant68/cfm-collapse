## Part 2: Revision Roadmap

Seat labels in the Source column are EIC, R1 (methodology), R2 (domain), R3 (perspective) and DA. The `R<n>` and `S<n>` transport references are not work ranks. Items follow immutable source-traceability order: first source seat (EIC, R1, R2, R3, DA), then that seat's finding number, then sub-claim id.

## Required Revisions * (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Replicate the swaps across existing models and a second latent seed, and report between-model spread | SC-1 | major | text: Section 6 "The EDM experiments use one dataset, three fully trained subset models (two seeds at 500 images" ; text: §6 "swaps use one latent seed and 500 samples per model. They leave out the 2000-image model" | 5 (EIC); 4 (R1) | EIC, R1 | must_fix | re_analysis: §5.3 Tables 1–2, §6 | evidence_gap_remains → claim: model-level headline ("on every model") |
| R2 | Add breadth beyond one pixel-space class-conditional setting | SC-2 | major | text: Section 6 "The EDM experiments use one dataset, three fully trained subset models (two seeds at 500 images" ; absence: §5–§7 and planned experiments — expected a latent-space or text-conditioned/guided swap experiment, or at least a discussion of whether the exact field and the two-decision picture carry over there; checked Abstract, §1, §2, §5.2–5.4, §6 items (v), (vii), (viii), §7, Broader impact statement | 5 (EIC); 4 (R3) | EIC, R3 | must_fix | new_data: §5, §6 planned items (v)–(viii) | claim_scope_unsupported → claim: title and abstract generality |
| R3 | Sharpen the contribution against collapse-time and hybrid-sampler work | SC-3 | major | text: Section 2 "What we add is narrower." ; figure: Figure 8, network choice (=L, vermillion) against the exact-posterior concentration curves (blue) on the three models | 4 (EIC); 4 (R2) | EIC, R2 | must_fix | section: Title, Abstract, §1, §2; re_analysis: Appendix D | claim_scope_unsupported → claim: "chosen early" as a new finding |
| R4 | Reposition or strengthen Theorem 4.1 | SC-4 | major | text: Section 1, "Our main result is a landing condition for one trajectory at a time (Theorem 4.1)." ; text: Section 5.4, "the hypothesis of Theorem 4.1(b) fail, since 34 of the 41" | 4 (EIC); 5, 4 (R2) | EIC, R2 | must_fix | section: §1, §4 (or re_analysis: exact→net runs with hand-over distance) | claim_scope_unsupported → claim: "main result" |
| R5 | Break the training-recipe confound in the memorising versus non-memorising contrast | SC-6 | major (EIC, R1); minor (R3) | text: §6 Scope of the experiments "the contrast between them is therefore not a contrast in training-set size alone" | 4 (EIC); 4 (R1); 3 (R3) | EIC, R1, R3 | must_fix | new_data: one subset-recipe non-memorising or recipe-crossed model; re_analysis: exact→net on 2000-image model | evidence_gap_remains → claim: memorisation contrast in Abstract, Contributions, §7 |
| R6 | Restructure to a ~9-page main text led by the result | SC-8 | major (EIC); minor (R1); major [SEVERITY-SOURCE: letter-fallback] (R2, R3) | figure: Figure 1 (page 2) versus Figure 6 (page 12) | 5 (EIC) | EIC, R1, R2, R3 | must_fix | section: whole main text | editorial_conformance_unmet → manuscript |
| R7 | Report the half-landing level as a criterion range, not σ ≈ 0.5 | SC-11 | major | table: Table 13, rows for the half-landing level under the four on-atom criteria | 5 | R1 | must_fix | sentence: Abstract, §7; re_analysis: threshold-free summary | claim_scope_unsupported → claim: "lands half from σ ≈ 0.5" |
| R8 | Fix the "≥ 97% when not near-tied" figure | SC-12 | major | table: Table 12, the public-model column restricted to d1/d2 below 0.9 with 23 samples kept | 4 (R1); 4 (R2) | R1, R2 | must_fix | sentence: Abstract; re_analysis: Table 12 intervals | reporting_requirement_unmet → table: Table 12 |
| R9 | Release checkpoints and per-sample outputs; report compute | SC-13 | major | absence: Reproducibility statement and Appendices D and E — expected a compute budget and a release statement for the subset-model checkpoints and the per-sample swap outputs; checked the Reproducibility statement, Appendix D Models and sampling, Appendix D Swap protocol, Appendix E and Section 6 | 4 | R1 (SPLIT with EIC S4; arbitrated) | must_fix | section: Reproducibility statement, supplementary material | method_reproducibility_unresolved → dataset: subset checkpoints and per-sample swap outputs |
| R10 | Correct "on every model" | SC-14 | major | text: Abstract "the exact denoiser then reaches for at least 83% of samples on every model" | 5 | R1 | must_fix | sentence: Abstract, Conclusion | claim_scope_unsupported → claim: "on every model" |
| R11 | Control for EDM preconditioning in the relative-error measurements | SC-21 | major | absence: Sections 5.2–5.4, Algorithm 2 and Appendix D — expected a statement that EDM VP preconditioning (skip coefficient 1, output coefficient −σ) makes the relative error tend to one as σ tends to 0 for off-atom states; checked main text, Algorithm 2, Table 3 and Figure 7 captions, Appendix D, and a search for skip, precondition and parameterisation | 4 | R2 | must_fix | re_analysis: §5.4, Algorithm 2, Appendix D | interpretive_ambiguity_remains → section: §5.4 |
| R12 | Restrict the deployer sentence in §7 | SC-25 | major | text: §7 Implications "Swapping in a diﬀerent ﬁeld at sampling time, at the levels where the image is chosen, does not stop a memorising model from copying" | 4 | R3 | must_fix | sentence: §7 Implications | claim_scope_unsupported → claim: sampling-time mitigation |
| R13 | Control for the rival geometric explanation of the "choice" clock (DA C1) | — | critical | text: Appendix D "is close to the share of points whose largest weight at σ = s is at least 0.9, 85 and 96%" and Section 5.3 "the learned endpoint is almost equidistant from its two nearest training images" | 4 | DA (corroborated by R2 W4, R2 W6, R1 W8, EIC W2) | must_fix | re_analysis: net→exact with exact field built from a disjoint reference set; new_data: network not trained on the set | evidence_gap_remains → claim: "chosen early" (title) |

### Required Item Details

> **Ordinal contract (#576/#670):** `R<n>` is a transport reference, never a work rank. Numbering follows immutable roadmap source order filtered to `must_fix`. Blocks are exactly R1..R13.

**R1: Replicate swaps across models and seeds**
- **Problem**: Each swap readout comes from one network, one latent seed and 500 latents. The intervals are conditional on that network and those latents. The second 500-image and the balanced 2000-image models exist but were not swapped.
- **Source**: EIC W1 ("Top ML conference reviewers will treat this as a single-setting case study"); R1 W2 ("the variance across training seeds and subsets, which is the unit those claims are about, is unmeasured"). DA M3 concurs.
- **Requirement**: Run both swap directions on the second 500-image model and the 2000-image model with a second latent seed. Report the spread across models next to the within-model intervals, including for the 83% figure and the half-landing level.
- **Acceptance criteria**: Tables 1–2 (or successors) include at least the two additional subset models and a second latent seed, with between-model spread reported beside within-model intervals.

**R2: Breadth beyond one setting**
- **Problem**: The evidence covers one dataset (CIFAR-10), one architecture and sampler (EDM, 18-step Heun), and pixel-space class-conditional models only. Copying matters in practice in latent, text-conditioned, guided systems.
- **Source**: EIC W1 (second dataset; second sampler or a flow-matching model); R3 W1 (latent / text-conditioned transfer). DA M5 concurs.
- **Requirement**: Add at least one second dataset (CelebA-32 or ImageNet-64, already planned) and a second sampler or flow-matching model, as EIC requires. Add a paragraph in §6 or §7 on what transfers to latent and text-conditioned diffusion, including whether the exact field is computable there (R3's minimum remedy). R3's stronger option, a swap on a latent model fine-tuned on a small captioned set, is encouraged.
- **Acceptance criteria**: The swap results are reported on at least one additional dataset and one additional sampler or model family, and a transfer and feasibility paragraph for latent and text-conditioned diffusion is present.

**R3: Sharpen the contribution against collapse-time and hybrid-sampler work**
- **Problem**: Exact→net hybrids, early and late decisions, and network swaps are prior work. The "chosen early" choice level matches the exact-posterior concentration that collapse theory predicts, and the title and abstract do not say so.
- **Source**: EIC W2 ("a narrow delta with an untested theorem and a negative detection result is likely to be judged incremental"); R2 W4 ("The novelty claim must rest on the exact→net and window results"). DA M6 concurs. Wording per Disagreement 3.
- **Requirement**: State in the abstract and introduction that the choice level matches exact-posterior concentration at noised test points, not as identity with Biroli et al.'s training-point collapse. Compute the collapse-level estimate for each subset size against the s at which =L reaches 0.5 and 0.9. Make the generalising network's late non-landing from an already-collapsed state the central claim.
- **Acceptance criteria**: The abstract and introduction state the correspondence with posterior concentration, a quantitative collapse-level comparison per subset size is reported, and the contributions list leads with the late non-landing result.

**R4: Reposition or strengthen Theorem 4.1**
- **Problem**: Theorem 4.1 is called the main result. R2 finds it is a classical vanishing-perturbation lemma. Its sufficient condition holds for 34 of 41 non-landing samples, its converse is asymptotic, and the paper says the measurements do not test it.
- **Source**: EIC W2 (test a prediction or present it as supporting explanation); R2 W1 (demote it); R2 W2 (state a finite-horizon, time-varying-ϱ form and test it). DA M2 concurs.
- **Requirement**: Do one of two things. (a) Demote Theorem 4.1 to a supporting proposition, cite the classical perturbation results, and state the empirical intervention as the primary contribution. Or (b) state a finite-horizon, time-varying-ϱ bound in EDM coordinates, record the hand-over distance in exact→net runs, and test its per-sample prediction (planned item ii).
- **Acceptance criteria**: Either the theorem is no longer labelled the main result and is positioned against cited classical results, or a finite-horizon prediction is stated and tested against recorded per-sample hand-over and endpoint distances.

**R5: Break the training-recipe confound**
- **Problem**: The memorising models (10 Mimg, no augmentation), the public model (200 Mimg, augmentation) and the undertrained 1000-image model (0.5 Mimg) differ in recipe as well as N. The contrast attributed to memorisation therefore cannot be isolated.
- **Source**: EIC W3; R1 W1 ("the late-landing failure is a property of that recipe and not of non-memorisation"); R3 W6 (deployer implications rest on it). DA M3 concurs. [CONSENSUS-3, R2 silent]
- **Requirement**: Run exact→net on the 2000-image model and report landing separately for its on-atom and off-atom samples. Add at least one model that crosses recipe and N once (a subset-recipe model at larger N, or a 500-image model trained with augmentation, planned item vi). Until then, restate the abstract, contributions, Implications and §7 deployer text as recipe-confounded.
- **Acceptance criteria**: At least one within-recipe or recipe-crossed comparison is reported, and every place that attributes the contrast to memorisation is either supported by it or explicitly qualified.

**R6: Restructure to a ~9-page main text**
- **Problem**: The main text runs to about 19 pages. Figure 1 is a sampler schematic, and the result figure first appears on page 12. Section 5.1 answers a different question.
- **Source**: EIC W5; R1 W13; R2 (summary); R3 (note on the cut). [CONSENSUS-4]
- **Requirement**: Cut to the conference page limit. Lead with Figure 2 and a simplified Figure 6(b). Keep §5.2–5.3 with Tables 1–2 and Figure 6, the Table 4 conclusion, and the Limitations scope paragraph. Move §5.1, Theorem 4.2, Algorithm 2, the Heun certificate and most of §5.4 to the appendix. Keep the caveats required by S10.
- **Acceptance criteria**: The main text fits a 9-page conference limit in the conference template, its first figure shows the choice-versus-landing result, and the swap tables plus a compact robustness summary remain in the main text.

**R7: Half-landing level as a criterion range**
- **Problem**: Across the four on-atom criteria of Table 13, the public model's half-landing level is 0.166, 0.506, 1.132 and 0.148. The 1/3 threshold sits in no gap of the d1/d2 distribution. Only the ordering (landing after choice) survives.
- **Source**: R1 W3. DA M1 concurs (the landing level may follow the threshold and hand-over distance).
- **Requirement**: State the robust ordering in the abstract and conclusion and give the half-landing level as a range across criteria. Add a threshold-free summary (the full d1/d2 curve or an AUC-type summary over s).
- **Acceptance criteria**: The abstract and conclusion no longer quote σ ≈ 0.5 or t = 0.67 as a model property without its criterion range, and a threshold-free summary is reported.

**R8: Fix the "≥ 97% when not near-tied" figure**
- **Problem**: On the public model the subgroup is 23 of 500 samples, selected on the network's own endpoint. The percentile bootstrap on it is degenerate, and for near-tied outputs "the chosen image" is only marginally nearest.
- **Source**: R1 W4; R2 W6. DA M4 concurs.
- **Requirement**: Report the per-model subgroup sizes wherever the figure appears. Use Wilson, Clopper-Pearson or Bayesian intervals for subgroup shares. Either drop the public-model subgroup figure or rephrase it as preservation of nearest-image ordering.
- **Acceptance criteria**: Every occurrence of the subgroup figure states its n, uses a non-degenerate interval, and no longer presents the public-model subgroup as the headline.

**R9: Release artefacts and report compute**
- **Problem**: The subset checkpoints and 1000-image snapshot are not stated as released. No compute budget is given. Per-sample outputs keep only d1, d2 and the nearest index.
- **Source**: R1 W5 (arbitrated against EIC S4 in Disagreement 1).
- **Requirement**: Release the subset checkpoints and per-sample swap outputs (anonymised for review). Report compute per training run and per swap sweep. Store top-k indices and distances per endpoint in future runs.
- **Acceptance criteria**: The reproducibility statement lists released checkpoints and per-sample outputs and gives compute per training run and per swap sweep.

**R10: Correct "on every model"**
- **Problem**: "At least 83% … on every model" covers three swapped models, one of them undertrained. The 2000-image and second 500-image models are not included, and "at least" reads as a bound when it is the minimum point estimate.
- **Source**: R1 W6.
- **Requirement**: Write "on each of the three swapped models (one undertrained)" with its interval, or run the missing swaps (R1) and restate.
- **Acceptance criteria**: The abstract and conclusion name the set of swapped models and give an interval for the minimum figure.

**R11: Control for EDM preconditioning**
- **Problem**: Under EDM VP preconditioning, D = x − σF, so the relative error tends to one near σ = 0 for any off-atom state. Part of the "approach ϱ = 1" reading is structural.
- **Source**: R2 W3.
- **Requirement**: State the parameterisation and its consequence. Compute ϱ and the radial ratio for a null denoiser (F = 0), or for an F of matched norm and random direction, along the same trajectories. Report only the excess over this control as learned contraction.
- **Acceptance criteria**: §5.4 states the parameterisation effect, and the null-denoiser control curves are reported next to the learned ones at least at σ = 0.585, 0.14 and 0.023.

**R12: Restrict the deployer sentence**
- **Problem**: "Swapping in a different field … does not stop a memorising model from copying" is supported only for swapping in the exact field, itself a perfect memoriser. Because it sits before the hypothesis label, it reads as a tested result.
- **Source**: R3 W2.
- **Requirement**: Restrict the sentence to "swapping in the exact field", or move it under the hypothesis label. Optionally run a trained-model swap (public model into the 500-image model, both directions).
- **Acceptance criteria**: The §7 sentence names the exact field as the swapped field or is under the hypothesis label, or a trained-model swap is reported that supports it.

**R13: Control for the rival explanation of the choice clock (DA C1, VALIDATED)**
- **Problem**: The =L clock tracks exact-posterior concentration at noised test points, which may be a property of training-set geometry. On the public model the "chosen" image is a near-tied nearest-neighbour label.
- **Source**: DA C1; corroborated by R2 W4, R2 W6, R1 W8 and EIC W2 (see DA-CRITICAL adjudication).
- **Requirement**: Rerun net→exact with the exact field built from a disjoint reference set (class test images or a held-out half), and with a network that never saw the training set. Add the reference curve of S6. Restate the "chosen early" claim to match the outcome. The author must acknowledge C1 in the response letter whatever the outcome.
- **Acceptance criteria**: The control results are reported against the original =L curve, and the title, abstract and §5.3 wording are consistent with what the control shows.

## Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Drop or move the loss-certification contribution, positioned against probability-flow ODE error analyses | SC-5 | major (EIC parent W2); minor (R2) | text: Section 2 "What we add is narrower." ; absence: Section 2 and Section 4 — expected citations of classical perturbation and contraction stability results and of probability-flow ODE error analyses requiring Jacobian control; checked the reference list, Section 2, Section 4, Appendix A.2 and Appendix B | 4; 4 | EIC, R2 | should_fix | section: §1 contributions, Appendix A.2 | claim_scope_unsupported → claim: third contribution |
| S2 | Attach the anonymised companion; restate the deferred argument as an appendix lemma | SC-7 | minor | text: Section 4 "the companion submission (Anonymous, 2026) gives the details" | 3 | EIC (R2 Question 5) | should_fix | section: new appendix lemma; supplementary material | editorial_conformance_unmet → manuscript |
| S3 | One convention-robust headline number in the abstract | SC-9 | minor | text: Abstract "on every model (88% with the switch at the nominal level)" | 4 | EIC | should_fix | sentence: Abstract | reader_traceability_reduced → section: Abstract |
| S4 | Hand-verify the Proposition B.2 hypothesis and say so; switch to the conference template | SC-10 | minor | text: Use of large language models "which so far has been checked only by model-based audits" | 3 (EIC); 3 (R1); 4 (R2) | EIC, R1, R2 | should_fix | sentence: LLM statement; Appendix B | reporting_requirement_unmet → section: Use of large language models |
| S5 | State that intervals on interpolated levels are conditional on interpolation; give bracketing grid levels | SC-15 | minor | text: §5.3 "Interpolated in log s between swap levels, this share passes 50% at s = 2.48 and" | 4 | R1 | should_fix | sentence: §5.3 | interpretive_ambiguity_remains → section: §5.3 |
| S6 | Add a nearest-image-of-Dθ reference curve to Figure 6b | SC-16 | minor | text: §5.3 "So =L does not mean that the network's sample comes close to a training image." | 3 | R1 | should_fix | re_analysis: Figure 6b | evidence_gap_remains → figure: Figure 6b |
| S7 | List the robustness script in the reproducibility statement | SC-17 | minor | text: Appendix D "Tables 12–15 recompute them from the stored per-sample outputs" | 5 | R1 | consider | sentence: Reproducibility statement | reader_traceability_reduced → section: Reproducibility statement |
| S8 | Drop the "written before the run" framing or timestamp future predictions | SC-18 | minor | text: §5.3 "Two predictions were written down before the run" | 4 | R1 | consider | sentence: §5.3 | interpretive_ambiguity_remains → section: §5.3 |
| S9 | Run the control that holds the handed state fixed and varies only the late field | SC-19 | minor | text: §5.4 "A control that holds the handed state" | 4 | R1 | should_fix | re_analysis: §5.4 window swaps | evidence_gap_remains → claim: landing depends on the handed state |
| S10 | Keep a compact robustness and scope-caveat summary in the 9-page main text | SC-20 | minor; minor [SEVERITY-SOURCE: letter-fallback] (R3) | text: §5.3 Reading "Both readouts depend on conventions." | 3 | R1, R3 | should_fix | section: §5.3 under Table 2; Limitations | reader_traceability_reduced → table: Table 2 |
| S11 | Cite classical perturbation and contraction results for Theorem 4.1(b) and Proposition B.1 | SC-22 | minor | absence: Section 2 and Section 4 — expected citations of classical perturbation and contraction stability results and of probability-flow ODE error analyses requiring Jacobian control; checked the reference list, Section 2, Section 4, Appendix A.2 and Appendix B | 4 | R2 | should_fix | sentence: §2, §4 | reader_traceability_reduced → section: §4 |
| S12 | Separate the two meanings of "collapse" | SC-23 | minor | text: Section 5.1, "Trained networks collapse at hard conditioning, late in training." | 5 | R2 | should_fix | sentence: §5.1, §2 | interpretive_ambiguity_remains → section: §5.1 |
| S13 | Align the theorem's coordinates with the measured EDM quantities | SC-24 | minor | text: Section 4.2 measurement protocol, "These are not the quantities of Theorem 4.1 in the coordinates" | 4 | R2 (DA minor concurs) | consider | section: §4.2 (subsumed by R4 option b) | interpretive_ambiguity_remains → section: §4.2 |
| S14 | Report TPR at 1% and 0.1% FPR for the detector comparison | SC-26 | minor | table: Table 4 — AUC only (baseline / C 0.990 / 0.983) on the 2000-image model with 501 of 1000 samples off-atom; no TPR at fixed low FPR | 4 | R3 | should_fix | re_analysis: Table 4 | evidence_gap_remains → table: Table 4 |
| S15 | Relate d1/d2 to the Carlini criterion; one all-class search; plan a descriptor-based check | SC-27 | minor | text: Appendix D "Top-2 and non-pixel versions of =L cannot be computed from the stored outputs." | 4 | R3 | should_fix | sentence: §5.2; re_analysis: all-class nearest-neighbour search | reader_traceability_reduced → section: Appendix D |
| S16 | One labelled-as-untested paragraph on early flagging at σ ≈ 1 and its cost | SC-28 | minor | text: §7 "Which samples will copy can already be read at σ ≈ 1" | 3 | R3 | consider | sentence: §7 | interpretive_ambiguity_remains → section: §7 |
| S17 | Restrict "by intervention, not only by correlation" to =L and exact→net | — | minor [SEVERITY-SOURCE: letter-fallback] | text: Section 5.3 "by intervention, not only by correlation" | — | DA (minor issue; see Disagreement 4) | consider | sentence: §5.3 | interpretive_ambiguity_remains → section: §5.3 |

## Revision Roadmap *

### Source-traceability checklist

> Immutable source order. This is not a work order. The author records `will_address`, `wont_address` or `not_on_point` later at the separate author-adjudication checkpoint.

- [ ] R1 — obligation `must_fix`: replicate swaps on the 2000-image and second 500-image models with a second latent seed; report between-model spread
- [ ] R2 — obligation `must_fix`: second dataset plus second sampler or flow-matching model; transfer paragraph for latent and text-conditioned diffusion
- [ ] R3 — obligation `must_fix`: sharpen the delta; state the correspondence with posterior concentration; collapse-level comparison per subset size
- [ ] R4 — obligation `must_fix`: demote Theorem 4.1, or state and test a finite-horizon EDM-coordinate bound
- [ ] R5 — obligation `must_fix`: within-recipe or recipe-crossed contrast; qualify memorisation attributions
- [ ] R6 — obligation `must_fix`: restructure to a 9-page main text led by the result figure
- [ ] R7 — obligation `must_fix`: half-landing level as a criterion range plus a threshold-free summary
- [ ] R8 — obligation `must_fix`: subgroup sizes and non-degenerate intervals for the ≥ 97% figure
- [ ] R9 — obligation `must_fix`: release checkpoints and per-sample outputs; report compute
- [ ] R10 — obligation `must_fix`: replace "on every model" with the swapped-model set and its interval
- [ ] R11 — obligation `must_fix`: state the EDM preconditioning effect; null-denoiser control
- [ ] R12 — obligation `must_fix`: restrict the §7 deployer sentence to the exact field or label it as a hypothesis
- [ ] R13 — obligation `must_fix`: disjoint-reference-set and unrelated-network control for the =L clock (DA C1)
- [ ] S1 — obligation `should_fix`: drop or move the loss-certification contribution, with ODE-error positioning
- [ ] S2 — obligation `should_fix`: attach the anonymised companion; appendix lemma for the deferred argument
- [ ] S3 — obligation `should_fix`: one convention-robust abstract figure
- [ ] S4 — obligation `should_fix`: hand-verify the Proposition B.2 hypothesis; conference template
- [ ] S5 — obligation `should_fix`: interpolation caveat and bracketing grid levels
- [ ] S6 — obligation `should_fix`: reference curve in Figure 6b
- [ ] S7 — obligation `consider`: list the robustness script
- [ ] S8 — obligation `consider`: pre-written-prediction framing
- [ ] S9 — obligation `should_fix`: handed-state control
- [ ] S10 — obligation `should_fix`: robustness and scope caveats kept in the main text
- [ ] S11 — obligation `should_fix`: classical stability citations
- [ ] S12 — obligation `should_fix`: disambiguate "collapse"
- [ ] S13 — obligation `consider`: theorem coordinates versus measured quantities
- [ ] S14 — obligation `should_fix`: low-FPR detector evaluation
- [ ] S15 — obligation `should_fix`: map the copy criterion to standard measures
- [ ] S16 — obligation `consider`: early-flagging paragraph
- [ ] S17 — obligation `consider`: restrict the "by intervention" wording

**Machine artifact note.** The closed `revision-roadmap/1.0` JSON core is not emitted here. No block manifest was bound for `proposed_targets[]`, and this synthesis was limited to writing this letter. The table rows above carry every field the core needs except block-level targets. The orchestrator should build the core with `scripts/revision_roadmap.py` against a block manifest.

