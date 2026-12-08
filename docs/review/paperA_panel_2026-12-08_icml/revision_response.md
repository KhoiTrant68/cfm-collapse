# Paper A — response to the ICML panel of 2026-12-08

- **Manuscript**: "Which Interventions Keep the Exact Conditional Flow on Its Training Set?"
  (`paper_theory/main.tex`), ICML 2027 layout.
- **Decision answered**: `editorial_decision.md`, Major Revision. This is round 2, after the
  2026-12-05 panel and its 2026-12-07 re-review.
- **Revised copy**: `submit/pdf/A_icml.pdf`, built 2026-12-09, 90 pages.
  - Pages below are pages of this build.
  - Table numbers are this build's. Where they differ from the review copy, both are given: the
    sign-rule table is now Table 6 (was 7); the spectral table is Table 7 (was 8); the learned grid
    is Table 18 (was 17); the notation and terms table is Table 3. Tables 14, 15 and 19 are new.
- **What was changed, and what was not**:
  - **No theorem statement or proof was changed.** None of the 483 changed source lines lies inside
    a theorem, lemma, proposition, corollary, fact, assumption, definition or proof environment
    (checked against the diff of commit `0a97ebf`).
  - **No GPU run was made in this round.** The new computations run on a CPU:
    - `scripts/theory/table2_per_seed.py`
    - `scripts/theory/finite_cutoff_midpoint.py`
    - `scripts/theory/negative_prompt_region.py`

    Their outputs are in `results/paperA_rev_20261209/`.
  - **Five references were added** to `refs.bib`. Title, authors and venue were checked against
    arXiv and OpenAlex.
  - **Commit and PR.** The revision is commit `0a97ebf` on `revise-A-panel-20261208`, in PR
    KhoiTrant68/cfm-collapse#45. This folder, with this letter, is added to the same PR in a
    second commit. Nothing is merged.

Status codes:
- **done**
- **partly**: what is missing is said.
- **not done**: the reason is given.
- **no change**: arbitrated by the editor, or answered in this letter only.

## Summary of changes

1. **Page limit.** The main text, Conclusion included, ends on p8 with about five lines free. The
   AI Use Statement starts on p9.
2. **Regimes.**
   - Table 1 maps every intervention onto three regimes:
     - positive priors;
     - hard conditioning on identifying labels;
     - hard conditioning on shared labels.
   - §5.5 states the hard class-label conjunction (Theorem B.7(c)) beside the conjunction.
   - §1 says that no deployed pipeline in the positive-prior regime is known.
   - The abstract names hard conditioning as the training regime of classifier-free guidance.
3. **Significance.**
   - A new §1 paragraph, "What the answer changes", gives one consequence for memorisation theory
     and one for guidance and composition design.
   - The audience is narrowed to those two groups.
   - The data-holder reading is restated as a membership test (App. A.1).
4. **Scope of the headline claims.**
   - Abstract: constant coefficients; "some subtracted"; the tie and the blend glossed; the band of
     negative scales; the spectral sentence reduced to its consequence.
   - "Only reweight" now carries "as t → 1" at every use.
   - The results are stated for the deterministic flow only (§8 and the Impact Statement).
5. **Finite cutoff.** The DA's Question 1 is computed. The result is in §8, and in App. F.2 with
   Table 15.
6. **Negative prompts.** The region of negative scales that blends is given in App. F.2 (Table 14)
   and summarised in a §5.5 paragraph.
7. **Learned runs.**
   - Per-seed counts are in Table 19, with the exact field's count on the same sources.
   - Tolerances are stated in §7 and in the Table 2 caption.
   - The oracle claim now reads "reliably only".
8. **Spectral agreement.** It is restricted to what the profile ξ = 0 establishes (§7, Table 7,
   Contribution 2).
9. **Impact Statement.**
   - Leakage is defined, and copy-reduction evidence is attributed per knob.
   - Guidance concentrating the endpoint law is stated as an observation.
   - The competing explanation of the guidance–memorisation reports is acknowledged.
   - Fixed-step sampling is "not a reliable mitigation", and the deterministic-flow scope is stated.
10. **Reproducibility.** The rebuilt scripts are named with their inputs. A compute paragraph and
    the lock file are added.

## Roadmap items, in source order (REV-01 to REV-37)

| Item | Status | What changed, or why not | Where (ICML) |
|---|---|---|---|
| **R1** (REV-01) eight pages | done | The main text, Conclusion included, ends on p8 with about five lines free at the foot of the right column. The AI Use Statement starts on p9 (rendered and checked). Cuts: the §1 paragraph "What transfers to trained samplers" (18 source lines) is replaced by "What the answer changes" (11); the audience sentence and the repeated exact-field disclaimer are merged (7 lines → 3); the Conclusion goes from 8 lines to 6 and no longer restates the abstract's spectral detail. No template or margin change. | p8, p9 |
| **R2** (REV-02) regime map; Thm B.7(c) | done | Table 1 is now "Endpoints of the exact flow in three regimes". It has columns for positive priors (h > 0), hard identifying labels and hard shared labels, and one row per intervention. §5.5 states Theorem B.7(c) in four lines beside the conjunction, the composite of Theorem 5.3: under hard conditioning on class labels, a two-class conjunction at a tie with nn(z) = {a, b} gives Pr(X₁ = z) > 0 for every w ≥ 0 under a Gaussian source, "a local result that does not say where the other sources end". | Table 1 p3; §5.5 p6 |
| **R3** (REV-03) deployed pipeline and its B | done | The §1 regime paragraph now (i) cites Gu et al. (2023): per-example labels raise memorisation; (ii) says noise augmentation (Ho et al., 2022) noises a per-record conditioning signal with a known bandwidth, "but we know of no deployed pipeline that then averages, guides or composes such labels across records, so the log-odds B that set our thresholds have no measured deployed value". The CIFAR-10 inpainting label stays only as an example of an identifying label. Its B is given only as a formula, B = \|yⁱ − yʲ\|²/4h² (App. C, "A bound after the two-atom handoff"), and the composition runs still fix a per-pair bandwidth giving B = 1 (§7). | p1 |
| **R4** (REV-04) significance within eight pages | done | New ICML paragraph "What the answer changes" closes §1 with one consequence for each audience. *Memorisation theory*: as t → 1 the support of the target is fixed by the number and signs of the combined fields. So label noise, label averaging, guidance with w ∈ [−1, 0) and bounded nonnegative schedules leave it on the training set, and a copy reduction in a trained sampler comes from the fit, the finite cutoff or the discretisation, which we do not separate. *Guidance and composition*: a two-condition conjunction at a tie blends above w_c ≈ 4e^{−2B}, exponentially small in each condition's confidence, and fixed-step samplers are not a reliable mitigation. The paragraph ends with what does not transfer. §1 and §8 keep their scope statements. | p2 |
| **R5** (REV-05) data holder | done | The audience sentence now reads "theorists of memorisation and … designers of guidance and composition rules"; the data holder is no longer an audience of the eight pages. App. A.1 (ICML) and §1 (TMLR) give the one use the results support, scoped to the exact field: p_i^(h)(y) is the true-positive rate, at zero false-positive rate, of a one-query exact-match membership test by an adversary who holds record i, and "no result here orders the leakage of a trained sampler below it". | p1; App. A.1 p16 |
| **S1** (REV-06) readable abstract | done | Abstract rewritten for a reader without the paper. It glosses the tie ("where two examples are the nearest to their midpoint (a tie)") and the blend ("the midpoint, a blend"). It gives w_c = 1/sinh²B with the condition it needs (two conditions with log-odds ±2B). The spectral sentence is reduced to its consequence: "In any dimension, eigenvalue signs decide whether a blend attracts an open set of sources, except at degenerate profiles." | p1 |
| **S2** (REV-07) appendix-only items | partly | §5.3 now gives F_w by its display: "the composite flow is ẋ = F_w(ζ) − x, with F_w the function" of Theorem 5.3(c). §4 already said that Fact 4.1 and Theorem 4.2 are known results stated in full in the appendix with these numbers (unchanged). Not changed: flags for eq. (21) and for v_p through Lemma B.3, and appendix numbers for results stated only in App. A.3. | p5 |
| **S3** (REV-08) compute, versions, seeds | partly | New "Compute" paragraph in the reproducibility statement: 11 to 63 minutes per learned composite on one GPU (an NVIDIA A30 where the run records the device). Versions: Python 3.12 with PyTorch 2.11 and CUDA 12.8, or PyTorch 2.13 with CUDA 12.9 for the ablations; the CIFAR-10 evaluations record PyTorch 2.13 with CUDA 13.0. The new one-dimensional computations run on a CPU with NumPy and SciPy. The seed of every run is stored with its results. The archive includes `pyproject.toml` and `uv.lock` for the CPU environment. Missing: a seed table, and a lock file for the GPU environments. | p15–16 |
| **R6** (REV-09) class in the abstract | done | Abstract: "Among such schedules and combinations with constant coefficients, leaving the training set needs three or more fields, some subtracted". This matches §9 ("Among combinations with constant coefficients …"). | p1, p8 |
| **R7** (REV-10) "only with an input centred at a known tie" | done | §1, Contribution 4: networks find the blend's basin "reliably only with an oracle input centred at a known tie". The same wording is in the appendix summary of the experiments and, in TMLR, in the abstract and §7. App. F.2 no longer calls the rescaled input necessary: after the one plain-input seed at 0.415, it reads "the blend needs the rescaled input in all but that seed". | p2, p22, p25, p82 |
| **R8** (REV-11) Table 2 per seed, with a tolerance | done | **Table 19** (new, App. F.2) gives per-seed counts out of 2048 for every Table 2 cell, plus the exact field's count on the same sources (834, 1798, 283). **Table 2 caption** now states: the same 2048 sources in every seed; binomial s.e. at most 0.011; the exact column is a probability under π₀ for two atoms and a fraction of 4096 sources for the triangle (s.e. at most 0.008); and the tolerance, "at the two-atom midpoint and the triangle centre, 'data, oracle' is within 0.012 of the exact field's fraction of the same sources in every seed". **§7** states the tolerances with their scope: within 0.012 in every seed shown, and within 0.036 in four of five seeds at B = 3. The TMLR text adds 0.029 at B ∈ {1, 2} and 0.018 on the triangle, except one seed at 5w_c. **`table2_per_seed.py`** reproduces every Table 2 entry, regenerates the sources and checks them against the stored end states. The flow is monotone, so the order of the end states must match the order of the sources: there is 1 order violation over 610 one-dimensional arrays, against about 660–690 per array for shuffled sources. | Table 2 p8; §7 p8; Table 19 p88 |
| **R9** (REV-12) rebuilt scripts | done | The reproducibility statement names both rebuilt scripts: `paperA_table9_offsupport_targets.py`, for the CIFAR-10 off-support targets, and `paperA_e7_learned_composition_nd.py` with `paperA_e7_summarize_nd.py`, for the d = 8 and d = 32 grid. Both read only files stored with the code: the stored CIFAR-10 samples, with each training draw regenerated from public CIFAR-10 by its seed, and the summaries and final states of the archived runs. The trained weights of that grid are not kept, and the text says so. | p15 |
| **R10** (REV-13) threshold case, edge-midpoint row | done | Table 6 (sign rule), last row: positive probability for w > N/(2 tanh²(B/2)) − 1, "probability 0 at or below it (Thm. C.12, which allows any priors off the edge)". The App. F.2 sentence matches: 1.368 w_c for the triangle at B = 2, "probability 0 at or below this value", by Theorem C.12 with B/2 for B and 2(1+w)/3 − 1 for w. For the author: see point 3 below. | p24; p76 |
| **R11** (REV-14) profiles at z | done (restriction route) | Not enumerated; the claim is restricted. §7: the sink rows keep a positive fraction, as Theorem 5.4(a) predicts. The source and saddle rows classify only ξ = 0, whose uniqueness is shown only for two atoms, so they "agree with Theorem 5.4(c) without testing it". Table 7 (was 8) caption says the same. Contribution 2: in symmetric configurations the matrix threshold is exact for the central profile ξ = 0, "which need not be the only one"; elsewhere it is sufficient. TMLR has "the only profile" and "sufficient, not exact". | p2, p8, p24 |
| **S4** (REV-15) abstract vocabulary, a split | no change required | Arbitrated. Answer to R2's point: the abstract now names the regime gap itself: "Under hard conditioning, the training regime of classifier-free guidance, a two-field average already blends, and for labels shared by many examples only local results hold." The interventions keep their usual names. | p1 |
| **R12** (REV-16) deterministic flow | done (computation not run) | §8: "All results concern the deterministic probability-flow ODE, not stochastic samplers." The TMLR limitation list adds that we do not know whether such noise moves sources out of the basin of a blend. Impact Statement: "our results concern the deterministic flow, not stochastic samplers". R2's Euler–Maruyama computation at the Theorem 5.3 configuration was not run in this round (R2 Q3 below). | p8, p9 |
| **R13** (REV-17) blending region of the negative-prompt recipe | done | **§5.5 "Negative prompts"**: the recipe v_unc + s(v_pos − v_unc) − s_neg(v_neg − v_unc) blends only if 0 < B(p_neg) < B(p_pos), and then only for a bounded set of negative scales at each s. At B(p_pos), B(p_neg) = 2, ¼ the set is (3.41, 6.06) at s = 0.91, which contains the 0.316 recipe, and equal scales s_neg = s ≤ 10 never blend there. **App. F.2 paragraph and Table 14**: the condition that defines the region (s_neg = G(ζ) := −H/Δ on the stretches where G decreases, with F′ = −ΔG′ at a profile); the intervals for three log-odds pairs and s from 0.5 to 10; and the equal-scale result (blends only at 2, 1 for s ∈ [0.97, 1.06]). **Qualified**: the abstract ("only for a bounded range of negative scales"), Contribution 1 ("only for a bounded band of negative scales") and §9 ("a negative prompt within a bounded band of scales"). Script: `negative_prompt_region.py`. | p1, p2, p7, p8; p76–77 |
| **S5** (REV-18) guidance concentrates the law | done | Impact Statement: "In our computed examples stronger guidance concentrates the endpoint law on fewer records (Figure 1(a,b)), which we have not proved in general". | p9 |
| **S6** (REV-19) per-knob attribution | done | Impact Statement: "Randomising the conditioning reduces copying in trained models (Somepalli et al., 2023a), and so does withholding guidance early (Jain et al., 2025), which with a fixed onset is a schedule in the class of Theorem 5.2". The other knobs are no longer said to reduce copying. | p9 |
| **S7** (REV-20) leakage and its readings | partly | **Leakage** is defined where first used (Impact Statement; App. A.1): "a record leaks when a sampler returns it, a copy, or a point from which it can be reconstructed". **App. A.1**, bullet "Whether a blend leaks depends on the criterion", maps a blend onto three readings: the Carlini ratio (a copy of both or of neither); a perceptual or copy-detection test (may reveal both); and reconstruction by an adversary who holds a_i and knows the pairing (a_j = 2z − a_i). It adds a sentence on duplicates. Not done: mapping each mitigation sentence, one by one, to a reading. | p9, p17 |
| **S8** (REV-21) modern Hopfield retrieval | done | One sentence relating the posterior-mean map to a modern Hopfield update (Ramsauer et al., 2021), with the contrast: there, one retrieval at low inverse temperature gives metastable averages; here, the inverse temperature t/ε² grows without bound, a single field ends on one training point, and a blend needs a subtracted field. It sits in the related-work block, which ICML moves to App. A.2 and TMLR keeps in §2. | p17 |
| **S9** (REV-22) negative-prompting and guided-flow citations | done | Added: Zheng et al. (2023) for guided flows; Ban et al. (2024) for negative prompts; Perp-Neg (Armandpour et al., 2023) and dynamic negative guidance (Koulischer et al., 2025). Their projected or time- and state-dependent negative terms have no constant coefficients and are not covered (App. A.2; Table 6 caption). The Table 6 caption also says that the unconditional-base rows include the negation of Liu et al. (2022). For the author: see point 5 below. | p18, p24 |
| **S10** (REV-23) "blend-like" | done | The term no longer appears. §7, App. A.1 and App. F.1 describe the measurement: "nearer in feature space to a pair average than to either image", with its threshold and the value at the 99% null quantile. The term is dropped rather than added to the terms table. | p8, p72 |
| **S11** (REV-24) "negative guidance" | done | For w ∈ [−1, 0), "negative guidance" becomes "guidance with w ∈ [−1, 0)" in the Impact Statement, §1 "What the answer changes" and App. A.1. The notation table (Table 3) gains a row: "guidance scale 1+w below one, sometimes called weak or negative guidance: a convex combination of the conditional and the unconditional field, covered by Theorem 5.1". Left to the author: the label "(Negative guidance.)" inside the statement of Theorem 5.1, which is part of a theorem statement. | p2, p9, p14 |
| **S12** (REV-25) generated half, nearest record, members versus non-members | not done | Needs SSCD features and new sampling on test-image top halves, on the GPU server; no GPU run was made in this round. | — |
| **S13** (REV-26) non-member null for the blend share; per-network intervals | not done | Same reason: the non-member null (test images, or one draw scored against another) and per-network intervals need SSCD features recomputed on the GPU. The pooled Wilson intervals remain. | — |
| **S14** (REV-27) most off-support samples are copies | done | §7: "Most are still SSCD copies of one image (0.715 and 0.752 at cosine 0.5), and 0.170 are nearer in feature space to a pair average than to either image, falling to 0.082 and 0.077 at the 99% quantile of a held-out null (Appendix F.1)." | p8 |
| **S15** (REV-28) the ranking in privacy terms | done (optional check not run) | As in R5: the ranking is stated as the TPR at zero FPR of a one-query exact-match membership test against the exact field. The optional CIFAR-10 check, whether top-ranked records are the ones the networks return, was not run. | p16 |
| **S16** (REV-29) "not a reliable mitigation" and threat model | done | "Not a reliable mitigation" appears in §1 "What the answer changes", App. A.1 (§1 in TMLR) and the Impact Statement. The threat model is the leakage definition and the criteria bullet of App. A.1 (S7). The positive control is described as it is: RK4 ends at the blend in one coding of the field (a rounding effect) and leaves it in another. | p2, p9, p16–17 |
| **S17** (REV-30) ratio criterion and constants | done | App. A.1 names the criterion: Carlini et al. (2023, §5.1), the ℓ₂ distance to a record over 0.5 times the mean distance to the 50 nearest training images. The claim is corrected: an exact midpoint is equidistant from its two records, so the criterion flags it as a copy of both records or of neither. The review copy's "never flagged" was wrong. The sentence moved from §1 to A.1 with the rest of the old "What transfers" paragraph. For the author: see point 4 below. | p17 |
| **S18** (REV-31) duplicates | partly | App. A.1: "Duplicated records add their weights to one atom, and a blend of two near-duplicates is a copy of both." Not done: counting near-duplicate pairs within each 2000-image CIFAR-10 draw, which needs SSCD features. | p17 |
| **S19** (REV-32) Table 2 triangle "exact" entries | done (relabel route) | Table 2 caption: "for the triangle the fraction of 4096 sources (s.e. at most 0.008)". The TMLR caption also gives the 32768-source values: 0.131 at 2w_c for the centre, and 0.409 and 0.294 for the edge midpoints at 2w_c and 5w_c. | p8 |
| **S20** (REV-33) "some subtracted field" | done | The abstract reads "some subtracted" and "some subtracted field". | p1 |
| **S21** (REV-34) critical-case sketch in §5.5 | done | §5.5: "For the conjunction at any two-atom tie (restricted log-odds ±B, 0), in any training set and dimension, the midpoint has positive probability under N(0, I_d) exactly when w > w_c (Corollary C.13): below w_c the only profile, ζ = 0, repels, so Theorem 5.4(c) gives a null basin, and at w_c Theorem C.12 applies." | p7 |
| **R14** (REV-35) t → 1 at every "only reweight" | done | Every main-text use carries the limit: the abstract; the Contribution 3 heading ("only reweight as t → 1"); §8, which explains the limit; §9; the Impact Statement ("they only reweight the training examples as t → 1, with some mass near a blend at a positive cutoff (Section 8)"); and App. A.1 ("in the limit t ↑ 1"). The §1 clause "our results do not say that such guidance only reweights" is a negation and needs no limit. | p1, p2, p8, p9, p16 |
| **R15** (REV-36) finite-cutoff mass | done | The DA's Question 1 is computed (`finite_cutoff_midpoint.py`; App. F.2 paragraph and Table 15). The script finds the threshold source by bisection and integrates with Radau at relative tolerance 10⁻¹¹. §8 states: at w = 0 on the two atoms of Theorem 5.3, 0.32 of the sources lie within 0.05 of the midpoint at ε = 10⁻³ for h = 0.05, and 0.017 for h = 0.2. The mass vanishes as ε → 0 but grows as h decreases at fixed ε, and it is not bounded uniformly in h, nor for learned fields. Numbers in DA Q1 below. | p8; p76–77 |
| **R16** (REV-37) the one transfer claim | done | "May shrink as the fit improves" is removed everywhere: dropped rather than labelled a conjecture, since DA Q2's test was not run. The attribution is scoped to the limiting target. §1 "What the answer changes": "as t → 1 … a reduction of copying they bring in a trained sampler comes from the fit, the finite cutoff or the discretisation, which we do not separate". App. A.1 and the TMLR §1 say the same. Impact Statement: "our result says only that such a reduction does not come from the limiting regression target the network is fitted to". | p2, p9, p16 |

## Devil's Advocate

### M1. The stated use of the exact reference (upheld in part)

**Data-holder use (upheld).** Addressed by R5 and S15. The data holder is no longer an audience of
the eight pages. What remains is the membership-test reading of p_i^(h)(y), stated for the exact
field only. The paper makes no claim that the ranking predicts what trained samplers return (DA Q4).

**Theory use (not upheld by the editor).** We keep it, and the eight pages now say what it is:
- §1: "the answer says which interventions change that target, as distinct from how well a network
  fits it; it does not say what a trained sampler produces".
- "What the answer changes" ends with "The atom-versus-blend dichotomy does not transfer".

We acknowledge the DA's observation that nothing in the paper shows a practical sampler approaching
the reference. The paper now presents the classification as a study of the regression target, the
last of the DA's three remedies. It no longer offers the classification as a reference that
samplers approach.

### M2. "Only reweight" at a cutoff

- **Wording gap: fixed (R14).**
- **Size: the DA's estimate is confirmed for sharp labels (R15).**
  - At u₀ = ℓ = 1 and h = 0.05 (B = 400), the fraction of sources within 0.05 of the midpoint is
    0.3235, 0.03307 and 0.003288 at ε = 10⁻³, 10⁻⁴ and 10⁻⁵. These are within 4% of 2Φ(Bε) − 1.
  - At h = 0.2 (B = 25) the fractions are 0.01651, 0.001451 and 0.0001251. The estimate is 21%, 37%
    and 59% too high there, because the trajectories leave the tie earlier.
  - The heuristic x⋆ ≈ (B − log(1/ε) + ½ log B)·ε/0.95 matches all six computed values within 1.4%.

Label averaging with sharp labels therefore leaves mass near the blend at practical cutoffs, as the
DA argued. The text now says so:
- §8 states the numbers and the scaling.
- The Conclusion and the Impact Statement carry "as t → 1".
- The Impact Statement adds "with some mass near a blend at a positive cutoff".

### M3. The one transfer claim (upheld in part)

- **Clause 1, the attribution.** It is now stated for the t → 1 target, and it names the finite
  cutoff and the discretisation as effects not separated from the fit (R16).
- **Clause 2, "may shrink as the fit improves".** Removed.

The DA's rival account says a network with a bounded Lipschitz constant smooths the switching layers
of width O(ε²), so the reduction need not shrink as the loss falls. This account is consistent with
Proposition D.1 and with our statement that the dichotomy does not transfer. We do not test it
(DA Q2), and the paper no longer claims anything that it contradicts.

### M4. The motivating interventions and the regime (upheld)

Addressed by R2 and R3:
- Table 1 maps every intervention onto the three regimes.
- §5.5 states the hard class-label conjunction (Theorem B.7(c)) with its locality.
- §1 states that no deployed pipeline in the positive-prior regime is known, so B has no measured
  deployed value.
- The abstract names hard conditioning as the training regime of classifier-free guidance, where a
  two-field average already blends and only local results hold for shared labels.

No practised instance in the positive-prior regime is given. The contribution is presented as
conditional on label-noise conditioning, in the abstract's opening clause.

### Strongest counter-argument

We accept it as a description of scope, with one qualification.

The classification concerns the limit t ↑ 1 of the exact flow at fixed h > 0. Three results show
how far samplers are from it, and the revision states all three in the eight pages (§1 "What the
answer changes", §7, §8):
- Proposition D.1, Table 2 and the CIFAR-10 runs show that trained samplers do not realise it.
- The new finite-cutoff computation shows that with sharp labels the exact flow itself is far from
  its limit at practical cutoffs.

The qualification: within the limit, the boundary does not move. At fixed h > 0 the sign rule and
w_c are exact statements about the target. What they decide is which interventions can change the
support of the regression target at all. That is the question the paper asks (§1), not what a
sampler returns.

### Unexamined premise: h = 0 versus h > 0

We agree that finite-cutoff quantities are continuous in h and that w_c → 0 as h → 0. Table 15
shows the cutoff mass near the midpoint growing as h decreases at fixed ε, and §8 says so.

The dichotomy is a property of the limit t → 1 at fixed h, and its order with h → 0 matters: at
h = 0 a two-field average blends (eq. (5)). We have not analysed which property of the
interventions, rather than of the limit, separates reweighting from blending. That stays open.

### Ignored alternative explanations

1. **The CIFAR-10 off-support samples**, smoothing by a regular network against under-training: not
   tested (DA Q2). The text no longer predicts that the reduction shrinks with the fit. §1 names the
   fit, the finite cutoff and the discretisation as effects we do not separate.
2. **The reports that guidance raises memorisation**: addressed in the Impact Statement, "any
   mechanism by which guidance sharpens a learned conditional law would predict the same reports,
   so they do not single out the exact field".

### Minor issues 1–8 of the DA

Each is handled in the row named:
1. "Blend-like outputs": S10 and S14.
2. Exactness in symmetric configurations: R11.
3. Table 2's exact column: S19.
4. Attribution in the Impact Statement: S6.
5. The tie condition in the abstract: S1.
6. The scope of the sign rule in the abstract: R6 and S20.
7. "No mitigation": S16.
8. The critical-case step: S21.

### Observation

No action. It agrees with the paper's own attribution of the fixed-strength core.

## Questions

### Journal-Fit Reviewer (EIC)

1. **Thm B.7(c) in the main text; why no global statement.** It is stated in §5.5 (p6), in four
   lines beside the conjunction, with its locality caveat. As the theorem's own wording shows, under
   hard conditioning the potential Ψ_t converges to ½|x|² plus a difference of piecewise-linear
   convex functions (Theorem B.7(a)). Its candidate limits include the virtual atoms v_J and the ties. Theorem B.7 shows
   that some of them attract open sets of sources, but it does not decide the basins of the others.
   A global statement would need those basins, so the theorem does not classify the endpoint law.
2. **Deployed setups where labels identify records.** Two such setups are named in §1:
   - noise augmentation of a per-record conditioning signal (Ho et al., 2022);
   - inpainting from the top half of an image, as in our CIFAR-10 runs.

   §1 states that we know of no deployed pipeline that then averages, guides or composes such labels
   across records (R3).
3. **What should a data holder do differently?** The App. A.1 list is condensed into the two
   consequences of "What the answer changes" (§1, p2). The data holder's one use is the membership
   reading of p_i^(h)(y) (App. A.1; R5, S15). The paper no longer addresses the data holder in the
   eight pages.
4. **A computable proxy for B.** The threshold depends on the priors only through the restricted
   log-odds of the combined conditions between the two records at their tie (Corollary C.13). For a
   trained class- or text-conditional model, a natural proxy is the implicit classifier's log-odds
   between the two records. Two caveats:
   - We have not tested any such estimate.
   - In the hard shared-label regime there is no threshold (Theorem B.7(c)).

   App. A.1 keeps "which we do not estimate, and which has no direct analogue for class or text
   conditioning".
5. **Hardware, run times, software versions.** Yes: the new "Compute" paragraph and `uv.lock`
   (S3). The GPU runs record their library versions in their result files. There is no separate
   lock file for those environments.

### Reviewer 1 (Methodology)

1. **Is ξ = 0 the only profile at z for the Table 15 source and saddle rows?** Not established
   beyond two atoms. We took the restriction route (R11): those rows now "agree … without testing"
   Theorem 5.4(c), and Contribution 2 says ξ = 0 "need not be the only profile".
2. **Shared sources and tolerance (R8).**
   - **Sources.** Yes, they are shared: the first 2048 of 16384 N(0, 1) draws with seed 20261021,
     the same in every seed and column. Checked against the stored end states (R8).
   - **Tolerance.** "Follow" is no longer used; the paper states distances instead. The data
     predictor with the oracle input is within 24 sources (0.012) of the exact field's count on the
     same sources at every Table 2 cell, and within 59 (0.029) at B ∈ {1, 2} over the full grid. On
     the triangle it is within 35 (0.018), except seed 0 at 5w_c (112 above, still rising as ε
     decreases). At B = 3, seeds 1–4 are within 72 (0.036); seeds 1 and 4 leave the midpoint empty
     just above w_c, where the exact count is at most 72, and seed 0 leaves it empty up to 5w_c.
     The velocity network with the same input comes this close only in some seeds and at some
     guidance strengths.
3. **Theorem C.12 at the edge-midpoint threshold.** The revised Table 6 row and App. F.2 apply it:
   Theorem C.12 allows any priors off the edge, and the reduction substitutes B/2 for B and
   2(1+w)/N − 1 for w. The row therefore reads "probability 0 at or below it". The reduction
   reproduces the stated threshold for every N: w′ > 1/sinh²(B/2) ⇔ w > N/(2 tanh²(B/2)) − 1.
   *The author should confirm that Theorem C.12's hypotheses hold for this reduction* (point 3
   below).
4. **Sign-changing schedules: is the only obstacle the lower bound on the covariance trace in (S2)
   where w(t) ∈ (−1, 0)?** *Author to answer.* This concerns the structure of the proof of Theorem
   5.2, which we have not changed. §8 still lists schedules that change sign as not covered; no
   remark on where the proof stops was added.

### Reviewer 2 (Domain)

1. **A deployed pipeline, and B for the CIFAR-10 label.** None is known (R3). For a CIFAR-10 pair,
   B = |yⁱ − yʲ|²/4h² (App. C). Its values at the training bandwidths h = 4 and 6 were not computed.
   The composition runs fix a per-pair bandwidth giving B = 1 (§7).
2. **Liu & Zuazua (2026) and single-class guidance with shared labels.** *Author to answer.* This
   needs a reading of their general-support result that we did not do in this round. App. C.1 is
   unchanged.
3. **Reverse-SDE sampler at the Theorem 5.3 configuration.** Not run. §8 and the Impact Statement
   now state that the results concern the deterministic flow, and that we do not know whether
   sampler noise moves sources out of a blend's basin (R12). The one-dimensional Euler–Maruyama
   computation stays open; it is CPU work.
4. **The (s, s_neg) region that blends; do equal scales ever blend?** (R13; Table 14, §5.5.)
   - **Condition.** The recipe blends only if 0 < B(p_neg) < B(p_pos). It then blends exactly for
     the values of G = −H/Δ on the stretches where G decreases, a bounded set at each s.
   - **Intervals at 2, ¼.** (3.41, 6.06) at s = 0.91, and (11.3, 88.3) at s = 3.
   - **Agreement with R2.** The lower end is 3.4 to 3.9 times s for s ≥ 1, as R2 found.
   - **Equal scales** s_neg = s, on a grid of step 0.01 in [0.05, 10], never blend at (2, ¼) or
     (3, ½). They do blend at (2, 1) for s ∈ [0.97, 1.06].
5. **Condition-annealed sampling (Sadat et al., 2024), a time-dependent averaging measure.** *Author
   to answer.* Table 1 lists condition annealing as not covered; no extension was attempted.

### Reviewer 3 (Perspective)

1. **Distance of each sample's top half to the query; off-support and copy shares of the generated
   half alone.** Not done (S12): needs a re-analysis with SSCD on the GPU server.
2. **For off-support samples judged copies, is the nearest record the queried one?** Not done (S12).
3. **Copy and blend shares for networks conditioned on test-image top halves, or scored across
   draws.** Not done (S12, S13): needs new sampling.
4. **Which criterion and constants?** Carlini et al. (2023, §5.1): the ℓ₂ distance to a record
   over 0.5 times the mean ℓ₂ distance from the generation to its 50 nearest training images.
   Because the normaliser depends only on the generation, a midpoint equidistant from two records is
   flagged for both or for neither, at any threshold δ. App. A.1 now says this and corrects the
   review copy's "never flagged" (S17).
5. **What decision should the data holder take, and does the ranking predict what the CIFAR-10
   networks return?** For the exact field, p_i^(h)(y) is the TPR at zero FPR of a one-query
   exact-match membership test for record i (App. A.1). The data holder can compute it before
   release. Whether it predicts what the trained networks return was not tested, and the text says
   no result orders a trained sampler's leakage below the reference.
6. **Under which threat model is a blend a harm, and what does fixed-step sampling fail to
   mitigate?**
   - **Leakage.** A record leaks when the sampler returns it, a copy, or a point from which it can
     be reconstructed (Impact Statement).
   - **When a blend is a harm.** It harms under a copy-detection or perceptual reading when it
     reveals both records, and under reconstruction by an adversary who holds one record and knows
     the pairing. Under the Carlini ratio it is a copy of both or of neither.
   - **Fixed-step sampling.** It fails to remove the blend endpoint: in the positive control, RK4
     ends at the blend in one coding of the field. Hence "not a reliable mitigation" (S16).
7. **Which knobs do Somepalli et al. (2023a) support? Is Jain et al.'s delayed guidance in the
   class?** Somepalli et al. support conditioning randomisation only. Delayed guidance with a fixed
   onset is a bounded nonnegative schedule of bounded variation, so it falls in the class of Theorem
   5.2. The Impact Statement now says both (S6).

### Devil's Advocate

1. **Fraction at the midpoint under label averaging.** Computed (R15, Table 15):

   | h | B | ε | fraction (computed) | 2Φ(Bε) − 1 |
   |---|---|---|---|---|
   | 0.05 | 400 | 10⁻³ | 0.3235 | 0.3108 |
   | | | 10⁻⁴ | 0.03307 | 0.03191 |
   | | | 10⁻⁵ | 0.003288 | 0.003192 |
   | 0.2 | 25 | 10⁻³ | 0.01651 | 0.01995 |
   | | | 10⁻⁴ | 0.001451 | 0.001995 |
   | | | 10⁻⁵ | 0.0001251 | 0.0001995 |

   - The estimate holds within 4% at h = 0.05. It is 21–59% too high at h = 0.2.
   - The log correction x⋆ ≈ (B − log(1/ε) + ½ log B)·ε/0.95 fits all six values within 1.4%.
   - The scaling is in §8, and the Conclusion and the Impact Statement state the limit.
2. **Does the CIFAR-10 off-support fraction change with capacity, training length or a
   layer-resolving input?** Not tested; it needs GPU runs. The clause it would test is removed
   (R16).
3. **Shared class labels at h > 0: do Theorems 5.1–5.4 apply with B the restricted log-odds, and why
   restrict to identifying labels (Assumption 1(iii))?** *Author to answer.* It concerns the scope of
   the theorems' hypotheses.
4. **Evidence that the record ranking predicts what trained samplers reproduce.** None; it was not
   tested. What remains is the exact-field membership reading (R5, S15). The data holder is no
   longer an audience of the main text.
5. **Two fields with schedules that change sign or are unbounded: is a blend known to be possible,
   or impossible?** Neither is known to us. Our results do not decide it, and §8 lists such
   schedules as not covered.

## Minor issues not carried as roadmap items

- **EIC 1, the symbol D** (training set, C_u − C_av, D_L): not changed. Renaming touches theorem
  statements, so it is left to the author.
- **EIC 2, artifact names**: not changed.
  - The reproducibility statement names the scripts as they are in the archive, including the
    internal `paperA_` prefix.
  - The new results folder, `results/paperA_rev_20261209/`, follows the same convention.
  - Renaming would touch the archive, the script paths and the checks, so it is left for a cleanup
    pass before submission.
- **EIC 3, substituted glyphs**: checked. The ICML PDF embeds only Type 0 and Type 1 fonts, with no
  Type 3 on any page. The substitutions seen in text extraction are not due to Type 3 fonts; we did
  not trace them further.
- **R2 4, regimes of the convergence theorems in §2**: already named in §2 (unchanged): two finite
  atomic laws with a constant weight (Liu & Zuazua), the stochastic sampler (Azangulov et al.), and
  disjoint convex supports, which exclude finite data (Cao et al.).
- **R3 1, "The consequence for sensitive data is negative"**: the Impact Statement now reads "The
  results are neither an attack nor a defence, and the answer they give for sensitive data is
  negative: …".
- **R3 3, moving the "not an attack or a defence" sentence into the main text**: moved into the
  Impact Statement (p9), which follows the main text. There is no room in the eight pages.
- **R3 4, excluding held-out images with near-duplicates from the copy-threshold null**: not done.
  It needs SSCD features on the GPU.

## Change markup

The PDFs carry no colour markup, and no latexdiff copy was produced in this round. The changes are:
- `git show 0a97ebf -- paper_theory/main.tex`: 485 insertions and 272 deletions;
- `paper_theory/refs.bib`: five entries;
- `scripts/checks/verify_paper_numbers.py`;
- the three new scripts.

## Cross-reference table (ICML build of 2026-12-09)

| Page | Place | Items |
|---|---|---|
| p1 | Abstract | S1, R6, S20, R13, R14, S4 |
| p1 | §1, opening and regime paragraphs | R3, R5, R2 (pointer to Table 1) |
| p2 | §1, contributions | R7, R11, R13, R14 |
| p2 | §1, "What the answer changes" | R4, R16, S11, S16 |
| p3 | Table 1 | R2 |
| p5 | §5.3 | S2 |
| p6 | §5.5, conjunction and Thm B.7(c) | R2 |
| p7 | §5.5, critical case; "Negative prompts" | S21, R13 |
| p8 | Table 2 | R8, S19 |
| p8 | §7 | R7, R8, R11, S10, S14 |
| p8 | §8 | R12, R14, R15 |
| p8 | §9 Conclusion (main text ends) | R1, R6, R13, R14 |
| p9 | Impact Statement | R12, R14, R16, S5, S6, S7, S11, S16; R3 minor 1 and 3; DA alternative 2 |
| p14 | Table 3, notation and terms | S11 |
| p15–16 | Reproducibility statement | R9, S3 |
| p16–17 | App. A.1 | R5, R16, S7, S15, S16, S17, S18 |
| p17–18 | App. A.2 | S8, S9 |
| p24 | Table 6 (sign rule), Table 7 (spectral) | R10, S9, R11 |
| p76–77 | App. F.2: negative prompts, Table 14; finite cutoff, Table 15; edge-midpoint threshold | R13, R15, R10 |
| p82 | App. F.2, learned runs (plain-input seed) | R7 |
| p88 | Table 19, per seed | R8 |

## Builds and gates (2026-12-09)

- **A_icml, 90 pp.** The main text ends on p8: the Conclusion's last line is followed by about five
  free lines in the right column. The AI Use and Impact Statements start on p9. 0 undefined
  references. One overfull box remains: 3.7 pt, the display in Theorem 5.3(c), which is unchanged.
- **A_iclr 94 pp, A_tmlr 99 pp, A_arxiv 99 pp.** 0 undefined references.
  - The new Table 19 is scaled to the text width in ICLR, which removed its 94.6 pt overflow.
  - ICLR keeps seven overfull boxes (4–40 pt) in appendix material. ICLR is not the target venue.
- **supp_A.** 1556 files (1449 from `results/`), 83.5 MB zipped. It includes the three new scripts,
  `results/paperA_rev_20261209/`, `pyproject.toml` and `uv.lock`.
- **`verify_paper_numbers.py`: 1321 passed, 0 failed** (976 at the 2026-12-07 build). New checks
  cover:
  - the per-seed counts and their source check;
  - the tolerances and their 3-decimal ceilings;
  - the exact counts on the same sources;
  - the finite-cutoff table;
  - the negative-prompt intervals and the equal-scale results;
  - the new caption and main-text strings.
- **`check_notation.py`**: clean, with two pre-existing `(1-t)` warnings.
- **Theorem statements and proofs**: unchanged (0 of 483 changed lines inside theorem-like or proof
  environments).

## For the author: needs your check or your answer

1. **App. F.2, negative prompts.** Check the identity F′ = −ΔG′ at a profile, and the argument that
   G increases outside a compact interval, which makes the blending set bounded at each s.
2. **App. F.2, finite cutoff.** The formula x⋆ ≈ (B − log(1/ε) + ½ log B)·ε/0.95 is a heuristic that
   the computation confirms within 1.4%. It is not a bound, and the text says so.
3. **Table 6, last row, and App. F.2.** Check that Theorem C.12 covers the edge-midpoint reduction
   at the threshold, with B/2 for B and 2(1+w)/N − 1 for w.
4. **App. A.1.** Check the constants of Carlini et al. (2023, §5.1), α = 0.5 and n = 50, and the
   corrected "a copy of both records or of neither". Check also the corrected statement in the
   Carlini paragraph and the binomial s.e. wording of the Table 2 and Table 19 captions.
5. **Table 6 caption.** Check that the unconditional-base rows include the negation of Liu et al.
   (2022) against their NOT formula. It was written from memory; their PDF was not downloaded.
6. **§5.5.** Check the four-line restatement of Theorem B.7(c).
7. **Two learned-run statements were weakened after the per-seed analysis.**
   - The TMLR §7 sentence now says velocity networks given the oracle input come close to the exact
     count "only in some seeds and at some guidance strengths". It used to say "in most seeds".
   - The B = 3 statement now notes that seeds 1 and 4 leave the midpoint empty just above w_c, and
     seed 0 up to 5w_c.
8. **Left to you because they touch theorem statements or notation**: the "(Negative guidance.)"
   label in Theorem 5.1 (S11), and renaming D (EIC minor 1).
9. **Questions only you can answer**: R1 Q4, R2 Q2, R2 Q5 and DA Q3.

## Not done in this round

- **S12, S13, R3 minor 4, and the near-duplicate count of S18**: need SSCD features and new sampling
  on the GPU server.
- **R2 Q3** (stochastic sampler, CPU) and **DA Q2** (capacity, training length, layer-resolving
  input; GPU): not run.
- **R3 Q1–Q3**, and the optional CIFAR-10 ranking check of S15.
- **CIFAR-10 values of B at h = 4 and 6**: formula only.
- **Remaining parts of S2, S3 and S7**:
  - S2: the remaining appendix flags;
  - S3: a seed table and a GPU lock file;
  - S7: the sentence-by-sentence mapping.
- **Colour change markup.**
