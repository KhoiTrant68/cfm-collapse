# Paper A — response to the ICML panel of 2026-12-10

- **Manuscript.** "Which Interventions Keep the Exact Conditional Flow on Its Training Set?"
  - Submission: `paper_theory/main_conf.tex`, built as `submit/A_icml_conf/main.pdf`, 87 pages.
  - Supplementary extended version: `paper_theory/main.tex`, built as `submit/A_icml/main.pdf`, 93 pages.
  - These page counts are those of the builds of commit `5022b3c` (corrected on 2026-12-11; the
    letter first gave 85 and 92 pages, counted before the last edits of the round). The page numbers
    in the tables below were read from those earlier builds and have not been checked again.
- **Decision answered.** `editorial_decision.md`, Major Revision. This is round 3, after the
  2026-12-05 and 2026-12-08 panels.
- **Scope of this round.** It covers the text-only part of the roadmap: R1–R10, R12, R13, and the
  text of R11. A second pass made the three should-fix items that needed new runs on the GPU
  server: S22 and S23 (non-member controls) and S25 (a composition run at a near-duplicate pair).
  - R11 needed no new run. The exact field had already been integrated by RK4 from the same
    sources in the runs that give the §7 fractions. The text now reports that control, together
    with an analytic bound.
  - The should-fix items S1–S26 are listed under "Not done in this round", except where a
    must-fix change also covers them.
- **Page and table numbers.** These refer to the ICML submission build of 2026-12-10, unless
  marked "ext." for the extended version.
- **What changed, and what did not.**
  - **Theorem statements.** Two places in main.tex lie inside a theorem, proposition or proof
    environment and differ from commit `713fc98`, checked by a diff restricted to those
    environments:
    1. The negative-prompt proposition (`prop:negprompt`, Proposition C.8 in the submission and
       F.1 in ext.) and its proof. These were added in the 2026-12-09 re-review round.
    2. The heading of the appendix sketch for Theorem 5.2. It was a bare "proofsketch" and is now
       "Proof sketch of Theorem 5.2".

    No other theorem, lemma, proposition, corollary, example, assumption, definition or proof
    changed.
  - **Runs.**
    - CPU, 3 s: `scripts/theory/table2_per_seed.py` was extended to every row of Table 2 and
      rerun, and it rewrote `results/paperA_rev_20261209/table2_per_seed.{json,md}`.
    - GPU 6, for S22, S23 and S25. Three new scripts, each writing to its own new results
      directory; no earlier result file was changed:
      - `scripts/experiments/nonmember_controls.py` → `results/nonmember_controls_20261210/`;
      - `scripts/experiments/cifar_neardup_composition.py` →
        `results/cifar_composition_neardup_20261210/`;
      - `scripts/theory/neardup_handoff_bound.py` (CPU, 16 processes) → the
        `handoff_bound_train*/` folders of the same directory.
    - A vLLM server owned by root held about 60 GB of GPU 6 throughout. We could not stop it (no
      sudo or docker access), so the runs used the remaining memory. Nothing ran on GPU 0.
  - **References.** No reference was added. Three cited papers were checked against their arXiv
    full texts for R8 and R12: Liu & Zuazua v2, Somepalli et al. (2023a) and Jain et al. (2025).
  - **Commit.** Nothing was committed or pushed from the GPU server, as its policy requires. The
    authors committed the changes as `5022b3c` on `main`.

Status codes: **done**; **partly** (what is missing is said); **not done** (the reason is given);
**no change** (answered in this letter only).

## Summary of changes

1. **Audience and significance (R1, R7, R10).**
   - The audience sentence (p1) now names memorisation theory first.
   - "What the answer changes" (p2–3) is rebuilt around memorisation and generalisation theory.
     - It states the sign rule as a necessary condition on the endpoint law.
     - It names the copying metric: the share of outputs that copy some record tends to one, and
       only the endpoint weights change.
   - The designer-facing content is one conditional sentence ("with positive priors …"). It names
     Theorems B.5 and B.7 as the operative results under hard conditioning.
   - The spectral criterion is offered as a reusable test.
2. **Limit-only status (R2).**
   - The finite-cutoff caveat now sits next to "only reweight" in Contribution 3 and in "What the
     answer changes", with the number 0.32 and a pointer to App. F.2.
   - §8 adds that as h → 0 the cutoff mass tends to that of the hard average, so no bound uniform
     in h can be small.
   - App. F.2 gives that limit with its reason. For the author: see point 2 below.
3. **One normalisation of B (R3).**
   - B(p) is the "half log-odds" in (12), §5.5, Table 3 and the Table 2 caption.
   - Contribution 2 says "conditions of log-odds ±2B" in both sources. The extended version said
     "B, 0, −B" until this round.
   - The triangle and simplex parameter is defined separately in Table 3: prior weight e^B on the
     favoured vertex, so the half log-odds at an edge is B/2.
4. **Proofs and numbering (R4, R5).**
   - The submission's appendix proves every result it states.
   - The reproducibility statement names the three results proved only in the supplement, with
     their supplement numbers. These numbers are written by a script from the build's `.aux`
     files.
   - The supplement opens its appendix with an auto-generated concordance: 17 shifted labels, plus
     the negative-prompt paragraph, which moves from App. C.8 to App. F.2.
5. **Critical case (R6).** §5.3 states the exact threshold (Corollary C.15) with a two-line sketch
   of w = w_c.
6. **Table 1 (R8).**
   - The hard shared-label column is filled from Liu & Zuazua v2 and Theorem B.7, with what stays
     open marked "open".
   - The caption defines "–" as not covered by this paper or by the cited results.
7. **Learned fields (R9, R13).**
   - Table 2 adds the rows B = 2, B = 3 (at 2w_c and 5w_c) and the triangle at 5w_c and 10w_c.
   - Table 19 gives every one of these rows per seed.
   - "Reliably" is gone. The claim now reads "in more than one seed only with an oracle input
     centred at a known tie, and even then not in every seed".
   - §7 reports the B = 3 seed failures, the spurious 0.048 at w = 0, and the 0.70 and 0.79 of
     sources that the triangle networks leave off every atom and off the centre.
   - Every non-transfer sentence carries "two MLP types, d ≤ 2".
8. **Truncation and discretisation (R11).** The CIFAR-10 runs behind §7 also integrate the exact
   field from the same sources by RK4 to the same cutoff ε = 10⁻⁴. Under the same off-support
   criterion it puts no sample outside the memorisation test for any of the six networks. Analytically its
   off-support probability at that cutoff is below e^{−10⁸}.
   - Doubling the networks' RK4 step changes their fractions by at most 0.008.
   - The gap (0.168 at h = 4 and 0.276 at h = 6) is therefore the networks' fit, not truncation or
     discretisation. Discretisation is bounded by the step-doubling test, which is the resolution
     F.1 claims ("discretisation thus explains little of the fractions").
   - This is stated in §7, App. A.4 and App. F.1.
9. **Cited text-to-image results (R12).**
   - App. A.1 and the Impact Statement now give each cited study's conditioning, prompts and
     metric, as checked against the papers.
   - They state the condition under which the exact-field inference applies, and say which runs
     meet it, which might, and which do not.
10. **Non-member controls (S22, S23).** The 10000 CIFAR-10 test images, which are in no training
    draw, are scored with the same instruments against each of the three training draws.
    - **The test is renamed for what it reports.** The 1-in-3 nearest-neighbour test calls all
      but 1, 0 and 2 of the 10000 test images off-support. So failing it does not make an image
      new. "Off the training images" is now "outside a (nearest-neighbour) memorisation test" in
      §7, A.1 (where the §1 sentence of the ICML layout sits), A.4 and F.1, and App. F.1 names the
      test after Yoon et al.
    - **The joint share is given with intervals.** Off-support and not an SSCD copy: 0.048
      [0.040, 0.058] (h = 4) and 0.067 [0.057, 0.078] (h = 6) at cosine 0.5; 0.074 and 0.116 at
      the 99% quantile 0.608. The by-seed ranges are given too, because the samples of one
      network share sources and conditions.
    - **The pair-average statistic now has a baseline.** With the pair chosen as for the samples,
      14, 17 and 24 of the off-support test images (0.0014 to 0.0024) pass it, and none at 0.608.
      For the samples the shares are 0.170, 0.082 and 0.077. Without the cosine floor the order
      reverses: 0.455 to 0.465 of the test images against 0.290 and 0.318 of the samples.
    - **Where the contrast comes from.** The statistic factors into the share that clears the
      floor and the share, among those, that is nearer the average than either endpoint.
      - At cosine 0.5, 0.645 and 0.641 of the samples clear the floor, against 0.007 to 0.008
        of the test images. Among those that clear it, 0.263 and 0.266 of the samples and 0.197
        to 0.300 of the test images are nearer, so the contrast comes from the floor.
      - At 0.608, only 23, 20 and 19 test images clear the floor, and none of them is nearer,
        against 0.235 and 0.251 of the samples. The text reports these counts and says that so
        few test images do not support a comparison.
    - **Pixels.** No off-support test image lies near a pair midpoint at ratio ½, and 1 of 29997
      lies near the hull, against 0.007–0.029 and 0.13–0.37 of the samples (Table 9).
    - **Caveats in the text.** The statistic shows proximity in descriptor space, not composites
      of two records. The test images are not matched to the samples in sharpness, so the
      baseline does not control for blur. At the calibrated thresholds the test images' copy share
      is fixed by the calibration and is not reported as a measurement.
    - **Where.** The new "Non-member controls" paragraph in App. F.1 (both sources). §7 of the
      submission adds "against 0.002 of held-out images, which lie farther away", within the
      same 8 pages. The extended version's §7 and A.4 add the reversal without the floor.
11. **A near-duplicate pair (S25).** No two of the 2000 images of the seed-0 draw are
    near-duplicates: the largest SSCD cosine between two of them is 0.805.
    - **Construction.** `cifar_neardup_composition.py` takes the two CIFAR-10 training pairs with
      the largest SSCD cosine (0.960 and 0.932; pixel distance 7.22 and 8.18) that have exactly
      one image in the draw, and adds the other image (N = 2001, one instance per pair). Each pair
      is a mutual nearest-neighbour pair, and every other image is farther than 4.7 r from its
      midpoint.
    - **Exact composite, B = 1, the same 512 sources and settings as the eight-pair run.**
      - No source ends at the midpoint below w_c.
      - At w/w_c = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107, 0.086 for the
        first pair and 0.039, 0.357, 0.869, 0.992 for the second.
      - No source ends at another image or is unresolved.
      - All 3584 handoffs of each instance pass the post-handoff test with the solver's class.
      - With tolerances 10⁻⁸/10⁻¹¹, the first pair gives every source the same class at
        0.9, 1.1, 2 and 5 w_c.
    - **What the descriptor says.**
      - The midpoint has SSCD cosine 0.98/0.98 and 0.948/0.962 to the two images, and at most
        0.49 to any other training image. It is a copy of both at cosine 0.5 and at the 95%, 99%
        and 99.9% quantiles; at 0.95 it is a copy of only one image of the second pair.
      - The memorisation test calls it off-support.
      - At cosine 0.5 and 0.608 the descriptor also calls six of the eight distinct selected
        pairs' midpoints copies of both, although their cosine to the farther image is at most
        0.81. At the 99.9% quantile it calls none of them a copy of both.
    - **Where.** A new paragraph in App. F.2 and one sentence added to the A.1 item "Whether a
      blend leaks" (both sources).

## Required revisions R1–R13

| Item | Status | What changed, or why not | Where (ICML) |
|---|---|---|---|
| **R1** audience and significance | done | **Audience sentence:** "For memorisation theory the results characterise the regression target; with positive priors they mark which guidance and composition recipes can move the support of its endpoint law as t → 1." **"What the answer changes"** opens "For memorisation and generalisation theory" with the exact-limit characterisation and the minimal mechanism (a signed combination of three or more fields). The designer-facing content is one conditional sentence: "with positive priors a conjunction … blends them as t → 1 above w_c ≈ 4e^{−2B}; under hard conditioning the operative results are Theorems B.5 and B.7, where it blends at every w ≥ 0 (locally for shared labels)". It closes with the spectral criterion as a tool, scoped like Theorem 5.4: "For other constant-coefficient recipes with positive priors, the eigenvalue signs of Theorem 5.4 decide, in any dimension, whether an open set approaches a blend at each nondegenerate profile, and, if every profile is nondegenerate and a face condition holds, whether the blend has positive probability." The non-transfer sentence left this paragraph; it is scoped in Contribution 4 and §7 (R9). | p1, p2–3 |
| **R2** limit-only status | done (reframing route) | **Contribution 3:** "only reweight as t → 1 with positive priors …; at a positive cutoff some mass stays near a tie (App. F.2)". **"What the answer changes":** 0.32 of the sources within 0.05 of the midpoint at ε = 10⁻³, h = 0.05, "a mass we do not bound uniformly in h (Appendix F.2)". **§8:** the mass "grows as h decreases, tending to that of the hard average, so no bound uniform in h is small". **App. F.2:** as h → 0 at fixed ε the flow tends to that of the hard average, which at t = 1 − ε is at εx₀ by (5), so the fraction tends to 2Φ(0.05/ε) − 1, essentially one. The abstract, the Figure 1 caption and the Impact Statement state the t → 1 scope at every use; the Impact Statement adds "with some mass near a tie at a positive cutoff (Section 8)". No ranking of interventions by replication risk is drawn from the limit. No uniform finite-cutoff result is claimed. | p1, p2, p3, p8, p9; p76 |
| **R3** one normalisation of B | done | (12) defines B(p) as the "half log-odds at the tie", and the same name is used at all six sites. The conjunction is stated for "conditions of log-odds ±2B" in the abstract, Contribution 2 and Theorem 5.3. The extended version's Contribution 2 said "log-odds B, 0, −B" and now reads the same as the submission. Table 3's row for B also defines the triangle and simplex parameter: p_{k,j} ∝ e^{B·1{j=k}}, so the half log-odds at an edge is B/2. The Table 2 caption points to that row. On the size of the error: misreading B as the full log-odds changes w_c ≈ 4e^{−2B} by a factor e^B, a factor 2 in the exponent. This equals e² only at B = 2. | p2, p7, p8; Table 3 p14 |
| **R4** proof completeness | done | **Proofs added:** the submitted appendix now contains the full proofs of Theorem B.7 and Example A.1. **Reproducibility statement:** "Every theorem, proposition, lemma, corollary and example of this paper is proved in full in its appendices". It then names the three results proved only in the supplement, with their supplement numbers: the per-source trapping test (Proposition F.4), the post-handoff envelope (Proposition F.10 and Corollary F.11), and the retention rule (Proposition F.12), with Lemmas F.6, F.8 and F.9. These numbers are macros that `scripts/checks/make_concordance_A.py` writes from the extended build's `.aux` file, so they cannot drift. **App. F, the certified-sink paragraph and Table 16:** they now say that only the lower bounds follow there and that the trapping test is proved in the supplement. **App. F.2, handoff paragraph:** the envelope and the retention rule are cited separately. | p16; p76, p79, p81 |
| **R5** numbering concordance | done (concordance route) | The extended version opens its appendix with "Numbering of the submitted paper". It lists every label cited in the submission whose number differs: 17 in the ICML layout and 17 in the ICLR layout, for example "Corollary C.15 is C.13". It adds the negative-prompt paragraph, App. C.8 in the submission and App. F.2 in ext. The paragraph is written by `make_concordance_A.py` from the four builds' `.aux` files. The script stops if a cited paragraph label moves without a name for it. `--check` exits 1 when the paragraph is stale; it reports "concordance up to date" for these builds. The reproducibility statement points to the paragraph by name. | ext. p14; p16 |
| **R6** Corollary C.15 in the main text | done (sketch route) | §5.3 states the corollary: for the conjunction at any two-atom tie, in any training set and dimension, the midpoint has positive probability under N(0, I_d) exactly when w > w_c (Corollary C.15). It then sketches the critical case in place: "at w_c, where ζ = 0 is nonhyperbolic, F_w ≥ κ min{ζ³, 1} on ζ ≥ 0 for some κ > 0 still pins the profile at 0, and a cone estimate puts the sources that reach z in null preimages of Lipschitz graphs (Theorem C.14)". | p7 |
| **R7** "fixed by the number and signs" | done | "With positive priors, label noise, label averaging, guidance with w ∈ [−1, 0) and bounded nonnegative schedules of bounded variation keep the endpoint law on the training set as t → 1, and among constant-coefficient combinations only a signed one of three or more fields can leave it." This is a necessary condition, and it is stated for the endpoint law. | p2 |
| **R8** Table 1, hard shared labels | done | The cells now read as follows. **Positive mixtures:** "class-label averaging (w = 0 below) charges a two-class tie (Thm. B.7(c))". **Guidance with w ≥ 0:** "fixed w > 0: a class atom or a tie of class atoms (Liu & Zuazua, 2026); mass at ties open". **Two-field combinations:** "finitely many endpoints (Liu & Zuazua, 2026); which carry mass open". **Conjunction:** "it charges a two-class tie for every w ≥ 0; no global result for w > 0 (Thm. B.7)". The caption defines "–" as "not covered by this paper or the cited results". **App. C.1:** "…converges, by their Theorem 2.5(i), to one of the finitely many nearest-support equilibria of the two class supports, so for every source the endpoint law is finitely supported (their Corollary 3.5). These equilibria need not be atoms; which of them are reached, and with what probability, we do not decide." **Checked against the paper (v2):** Theorem 2.5 holds for any λ ≥ 0 and unrelated supports. Corollary 3.5 gives a finitely supported terminal law. Corollary 3.7 needs nested compact supports and λ > 1 (w = λ − 1 is our mapping), and confines endpoints to the class atoms and the points with several nearest class atoms. | Table 1 p3; App. C.1 p35 |
| **R9** scope of non-transfer | done | **Abstract:** "Our standard velocity MLPs (d ≤ 2) miss the blends". **Contribution 4:** "Our standard velocity MLPs in d ≤ 2 miss the blend; networks reach its basin in more than one seed only with an oracle input centred at a known tie, and even then not in every seed". **Impact Statement:** "(two MLP types, d ≤ 2)". **§8:** "Blend runs use two MLP types in d ≤ 2". **Data-predictor exception:** the Table 2 caption says "data: predicts X₁ (one seed blends at B = 1, 2w_c)". The sentence "The dichotomy does not transfer to the networks we trained" is removed from §1. | p1, p2, p8, p9 |
| **R10** copying metric; per-record exposure | done | "What the answer changes" says: "the share of outputs that copy some training record tends to one, and only the endpoint weights, which set how often each record is returned, change". App. A.1 gives the per-record exposure summary: n_eff = 1/Σᵢ(pᵢ^(h)(y))², the most exposed record is returned with probability at least 1/n_eff, and the CIFAR-10 mean of n_eff over the 48 conditions. **Impact Statement:** the dual-use sentence is symmetric, "this raises the exposure of the favoured records, as label noise lowers it by spreading the weights (Theorem 4.2), and as t → 1 neither changes the share of outputs that copy some record". | p2, p9, p17 |
| **R11** learned error versus truncation | done (the requested control, from the existing runs) | **The control.** The runs that give the §7 fractions (`exp_c_cifar_transfer.py`, summarised by `summarize_s10_cifar.py`) integrate each network by RK4 in τ = −log(1 − t) with step 0.02, from 16 shared sources at each of the 48 conditions. From the same sources and in the same runs, they integrate the exact field by RK4 in τ with step 0.005, in double precision. Along every path the exact field stays within RK4's stability bound, with β tr Cov · dτ ≤ 0.44 < 2.8. At ε = 10⁻⁴, under the same criterion (nearest image within ⅓ of the second nearest), the exact field puts **none** of its samples off support for any of the six networks (h = 4 and h = 6, three seeds each). The run directory also holds an h = 0 network that the paper does not use; its exact arm is the closed form, not RK4, and it is excluded from the text and the checks. **Discretisation.** Integrated with step 0.04, the networks' off-support fractions change by at most 0.008 (largest change 0.0078, at h = 6, seed 0), and at least 0.97 of the samples have the same nearest training image at both steps. **Analytic bound** (App. F.1, "The exact field at the same cutoff"): at ε = 10⁻⁴ the exact field has the interpolant's law Σᵢ pᵢ N(t aᵢ, ε² I). An off-support sample needs \|Z\| > 1.8 × 10⁴ (g ≥ 7.24, \|aᵢ\| ≤ 52), which has probability below e^{−10⁸}. **Text.** §7: "The exact field, integrated by RK4 from the same sources, puts none outside it (probability below e^{−10⁸}), and doubling the networks' step moves their fractions by at most 0.008 (Appendix F.1), so the gap is the networks' fit, not truncation or discretisation." App. A.4 says the same. (The test is the memorisation test of S22; the extended version gives the law behind the bound in place.) The concession in A.4 that contradicted F.1 is removed. **Copy shares.** The SSCD copy shares come from a second integration of the same networks at the same step and cutoff (389 and 622 of 2304 off support, against 0.168 and 0.276 in the first), and §7, A.4 and F.1 now say so. **Consistency.** "What the answer changes" said the fit, the cutoff and the discretisation are not separated; it now says "which we separate only for our own networks (Section 7; Appendix F.2)", and the same clause in §1 was dropped. All of these numbers are checked by the verifier against the run files. | p8; p22; p72 |
| **R12** conditioning regime of the cited reductions | done | **Checked against the full texts:** Somepalli et al. (2023a, LAION-10k fine-tuning of SD 2.1) and Jain et al. (2025, CVPR, static and dynamic transition points). **App. A.1, rewritten:** both studies report a percentile of an SSCD similarity, not the copy share. Somepalli et al. prompt with the training captions. Their Gaussian-noise arm (noise on the text embedding during training) gives positive priors. Random caption replacement does so only at prompts its replacement law can produce, which we do not check. Jain et al. sample unconditionally up to a fixed time t₀, which is guidance weight w = −1 in our parametrisation, and then guide with a fixed weight. They do this at LAION training captions and at an Imagenette class template. The exact fields are Lipschitz on [0, t₀], so the flow map preserves null sets, and from t₀ the schedule is one of Theorem 5.2(c). The same argument covers their opposite guidance before t₀, because that is also a fixed combination of exact fields. The junction at t₀ is written out in a new paragraph of App. C.5, "Guidance that starts at a time t₀", to which A.1 points (2026-12-12). A transition time that depends on the trajectory, as in their dynamic variant, is not covered. **Condition stated:** positive priors, or a prompt that identifies one training image under hard conditioning, by Theorem 5.2(b) and its time-dependent extension in App. C.5, which starts at any t₀. **Classification of the runs:** the condition holds for the Gaussian-noise arm; it holds for the LAION-caption runs only if those captions identify one image, which we have not checked; it fails for the Imagenette template, where we prove only local results (Table 1, last column). **Impact Statement:** says the same in four lines: "fixed guidance, or guidance withheld up to a fixed time" leaves the limiting target on the training set under that condition. It adds that neither study measures the copy share. The §1 paragraph draws the inference only under positive priors. For the author: see point 1 below. | p9; p16 |
| **R13** learned results without selection | done | **Table 2 rows added:** B = 2 (2w_c), B = 3 (2w_c, 5w_c), and the triangle centre at 5w_c and 10w_c. All are copied from Table 18 and the per-seed file. **Table 19:** gives every new row per seed. **Wording:** "reliably" is replaced by "in more than one seed only … and even then not in every seed" in the Table 2 title, Contribution 4 and the Impact Statement. **§7 reports:** the standard velocity MLPs "at B = 3 put 0.048 of their sources at the midpoint at w = 0, where the exact field puts none"; on the triangle they end "on average 0.70 and 0.79 of their sources farther than 0.1 from every atom and from the centre at 5w_c and 10w_c"; "at B = 3 seed 0 leaves the midpoint empty up to 5w_c and seeds 1 and 4 just above w_c". **Table 19 caption:** scopes its tolerance to the rows where it holds (B ∈ {1, 2} and the triangle at 2w_c, within 24 of 2048 sources). | p2, p8, p9; p84 |

## Should-fix items made with new runs

| Item | Status | What changed | Where (ICML) |
|---|---|---|---|
| **S22** rename; joint share; non-member control | done | Summary item 10. "Off the training images" is now the memorisation test in §1, §7, A.1, A.4 and F.1. The joint off-support-and-not-copy share is given with Wilson intervals and by-seed ranges. The test is run on the 10000 held-out test images. In this layout the §1 sentence the panel quoted now sits in App. A.1 (p16). | p8, p16; p72 |
| **S23** baseline for the pair-average statistic; definition, floor and intervals in App. F.1 | done | Summary item 10. Definition, cosine floor, 0.170/0.082/0.077, and the held-out baseline at both floors, with and without the floor. The two factors of the statistic are reported, and the conclusion is stated per threshold. | p8; p72 |
| **S25** composition at a near-duplicate pair (consider) | done | Summary item 11. Two near-duplicate instances, exact composite with certified handoffs, and the SSCD and memorisation-test readings of their midpoints. | p17; p81 |

## Our own review of the revision

Before submitting, the revised passages were reviewed adversarially four times.

1. **First review: 29 confirmed issues, all fixed in both sources.** The main ones:
   - The extended version still had "log-odds B, 0, −B" (R3).
   - Two non-transfer sentences had lost "standard" or "d ≤ 2" (R9).
   - The Table 2 title omitted the plain-data seed (R9).
   - App. A.4 still conceded a truncation effect that F.1 rules out (R11).
   - App. A.1 misdescribed what the cited systems do (R12).
   - The 0.170 pair-average share lacked its cosine floor (S23, wording only).
   - Table 19 and its script did not yet cover the new Table 2 rows (R13).
   - An unscoped "only through" (R7).
   - The Lipschitz-graph wording at w_c (R6).
   - A wrong cross-reference in App. A.1.
   - The triangle's B was undefined (R3).
2. **Second review: 33 findings, 15 confirmed by a skeptical verifier, 10 distinct issues.** It
   covered the diff since the first review, the page-fit trims and must-fix coverage. All ten are
   fixed in both sources:
   - **A.1 (R12).** "Reversing the guidance early … is not covered" contradicted the argument just
     before it. Opposite guidance before t₀ is covered; only a trajectory-dependent transition time
     is not.
   - **Impact Statement (R12).** The Gaussian-noise arm samples with fixed guidance, so the premise
     now reads "fixed guidance, or guidance withheld up to a fixed time".
   - **"What the answer changes" (R1).** The spectral sentence had dropped "with positive priors"
     and merged parts (a)–(c) of Theorem 5.4. It now states the profile-wise test and the
     whole-blend test with its face condition, as the abstract does.
   - **"Near a blend" (R2).** At a positive cutoff with positive priors there is no blend, so the
     phrase became "near a tie" in Contribution 3, §8, the TMLR limitation and the Impact
     Statement.
   - **Page-fit trim.** "The blend thus needs a conjunction …" was false, since negative prompts
     blend without a conjunction. It now reads "A conjunction thus blends only if its conditions
     conflict at a tie".
   - **TMLR-only row of Table 1.** "As the row above" pointed at the wrong row; the cells of the
     affine-combination row are now copied.
   - **App. F.2, h → 0.** "Ends at εx₀" became "at t = 1 − ε is at εx₀ by (5)".
   - **App. A.4.** Its opening sentence was printed twice in the submission (S6); the duplicate is
     deleted.
   - **App. F.2, handoff sentence.** It was a garden path. It now carries "there" and names our
     Lemma C.9, which is the supplement's F.7. The reproducibility statement names the lemma too.
   - **R11.** The SSCD copy shares come from a second integration of the same networks, not from
     the RK4 pass that gives 0.168 and 0.276. §7, A.4 and F.1 now say so. While fixing this we
     found the exact-field RK4 control in the same runs and reported it (R11 above).
3. **Third review, of the R11 control and the fixes above: 11 confirmed findings, 8 distinct
   issues; a follow-up check of those fixes confirmed 4 more.** All are fixed in both sources:
   - **Six networks, not seven.** The run directory of the R11 control also holds an h = 0
     network that the paper never introduces, and for it the exact field is the closed form, not
     RK4. F.1 now says "for any of the six networks", and the verifier reads only the h = 4 and
     h = 6 runs.
   - **"End at the same training image"** described the step-doubling statistic wrongly. It is
     the share of samples whose nearest training image is the same at both steps, which is what
     F.1 now says.
   - **Which integration.** "A second integration" could be read as the doubled-step run. §7 and
     A.4 now say "a second integration at the same step (and cutoff)". In both A.4 versions the
     Table 9 sentence is attributed to that integration too, because Table 9 is computed from it.
   - **"Which we do not separate."** "What the answer changes" and the TMLR practice item still
     said that fit, cutoff and discretisation are not separated, while §7 and F.1 now separate
     them for the CIFAR-10 networks, and App. F.2 does so for the d ≤ 2 occupancy at B = 3. Both now
     read "which we separate only for our own networks (Section 7; Appendix F.2)", and the same
     clause in §1 is dropped.
   - **Limitations versus A.1.** Limitations said that schedules that change sign are not
     covered, while A.1 now covers opposite guidance before a fixed t₀. A first rewording was
     wrong in three ways: it omitted bounded variation, it called schedules with w ≤ −1 not
     covered although Theorem 5.2(c) covers them with p and q interchanged, and it contradicted
     the hard-conditioning result for schedules O(ε^{−γ}), γ < 2. The final wording: "state-
     dependent weights and, with positive priors, schedules that are unbounded, of unbounded
     variation near t = 1 or with values in (−1, 0) arbitrarily close to t = 1 without being
     constant there are not covered". For the author: see point 6 below.
   - **A three-vote check of that sentence.** All three votes found the sentence itself correct.
     They found that it exposed five passages that dropped "of bounded variation", "bounded" or
     "fixed", which claimed coverage that the Limitations rule out (for example w = 1 +
     sin(1/(1 − t)), which is bounded and nonnegative but of unbounded variation). The qualifiers
     are now added in the Conclusion, App. A.1 (the TMLR introduction), the TMLR opening of §5 and
     its contribution list, the comparison table and the TMLR related work. ICLR Contribution 3
     described the cited fixed-strength results as covering "schedules square integrable about the
     limit in log time". App. C.1 says the density route also needs an absolutely continuous
     weight of finite variation, so it now reads "some absolutely continuous schedules
     (App. C.1)".
   - **A last check of those qualifiers** found five more unqualified places, all fixed:
     - the bold header of Contribution 3 (both versions) now says "fixed two-field combinations";
     - Contribution 3 put "at fixed strength" over schedules. It now reads "for two laws at fixed
       strength and some absolutely continuous schedules", and the new part is "nonnegative
       schedules of bounded variation with jumps or slow approach (Thm. 5.2(c))";
     - §5.3: "rules out every fixed combination of two fields";
     - the ICLR related-work sentence: "nonnegative schedules of bounded variation";
     - in the TMLR contribution, the condition belongs to the two cited works together
       ("together they also cover …"), not to Liu & Zuazua alone.

     A missing comma in App. A.1 is also fixed.
   - **Impact Statement.** "If …, or if the prompt identifies one training image, then fixed
     guidance, or guidance withheld up to a fixed time, leaves …" (a garden path before), and the
     last "near a blend" at a positive cutoff became "near a tie".
   - **main.tex leftovers.** Two sentences still said "nearer in feature space to a pair average";
     they now state the cosine floor, as the submission does.
4. **Fourth review, of the S22, S23 and S25 text against the result files.** There were three
   lenses (claims against data, interpretation, consistency across both sources), with two
   skeptical verifiers per finding. Before the review, a check of the two new scripts found that
   the docstring of `cifar_neardup_composition.py` misstated the draw's most similar pair, that
   the run's reuse check compared too little, and that the first draft of the non-member text
   lacked the unfloored statistic and the per-seed spread. All of these were fixed first. The
   review then raised:
   - **One error, confirmed by both verifiers, in two findings.** The extended version said the
     descriptor calls the near-duplicate midpoint a copy of both "at every threshold of
     App. F.1". Its sweep goes up to 0.95, and the second pair's midpoint is at 0.948 to one
     image. Both sources now name the thresholds. The extended version says that at 0.95 the
     midpoint is a copy of one image only. The second pair's cosines are printed as 0.948 and
     0.962.
   - **One overstatement, confirmed by one of two verifiers.** "The seeds spread more than the
     Wilson intervals allow" did not follow from the data: a χ² test across seeds gives p ≈ 0.08
     at h = 4. The sentence now says the intervals treat the samples as independent and may be
     too narrow, and that the by-seed ranges show the spread.
   - **Adopted minor findings:**
     - "The contrast comes from the floor" was inferred, not shown. The script now writes the
       statistic's two factors, which confirm the inference at 0.5. At 0.608 the text reports
       the counts only (summary item 10).
     - The pixel comparison now gives the midpoint column too (0.007–0.029), not only the hull
       column.
     - "Failing it says only that a sample is not a pixel copy" was stronger than a relative
       test allows: a near copy of two near-duplicates also fails it. It now reads "failing it
       does not make an image new".
     - "The ratio test" is now "the memorisation test". App. F.1 now ties that name to Yoon et
       al.'s criterion.
     - The A.1 item said the near-duplicate pairs were "added to a training draw". It now says
       each pair is completed by adding one image.
     - The distinct-pair midpoints' cosine to the farther image (at most 0.81) is now given,
       which separates them from the near-duplicates (0.948 and 0.98).
     - In the TMLR build, App. A.4's sentence is printed inside §7. There it pointed to §7 for
       a definition that only the conference layout prints. It now defines the test in place.
     - The TMLR "What transfers" bullet now carries the held-out baseline.
   - **Not adopted (both verifiers refuted):**
     - that the 8-page §7 sentence invites a composite reading;
     - that "no two of the 2000 images are near-duplicates" leans on the copy thresholds;
     - that the old App. F.1 sentence on separating a copy from a blend contradicts the new text.

## Builds and gates (2026-12-10)

- **Builds.** All targets were rebuilt after the GPU pass: `A_icml_conf`, `A_iclr_conf`,
  `A_icml`, `A_iclr`, `A_tmlr`, `A_arxiv` and `supp_A`. Page counts of the builds of `5022b3c`:
  87, 92, 93, 99, 103 and 103.
  `supp_A` has 1596 files in a 92.2 MB zip, under the 100 MB cap. It includes the three new
  scripts and their summaries, run files and handoff certificates. The two 2001-image
  near-duplicate instances (74 MB each) are left out, as `build.py` lists, and
  `cifar_neardup_composition.py` rebuilds them. Before the GPU pass `supp_A` had 1573 files in a
  90.1 MB zip. It now includes `scripts/mechanism/exp_c_cifar_transfer.py`, which is named in the
  text for R11, and the summary and 12 small JSON files of that script's first run (`results/exp_c_cifar_transfer_20261022/`).
- **Page limit.** In the ICML submission the main text, Conclusion included, ends on p8 and fills
  both columns exactly (the last line of each column is line 438). There is no free line left:
  any further addition to the main text needs a matching cut. The AI Use Statement starts on p9. Before the trims below,
  the Conclusion had moved to p9. The GPU pass added the held-out baseline to §7 and moved it
  again by one line. Four §7 phrases were shortened to make room, again with no content removed:
  "(probability below e^{−10⁸})", "with label noise alone", "are SSCD copies" and "held-out
  images, which lie farther away".
  - **Trims, with no content removed:**
    - three Table 1 cells reworded, saving one line each;
    - the Table 2 caption shortened: the triangle B now points to Table 3, and the oracle
      sentence is shorter;
    - shorter wording in eight paragraphs, chosen where the last line was short.
  - In the ICLR submission the Conclusion is on p10, as before this round.
- **Cross-references.** No `??` and no undefined reference or citation in any build.
- **Overfull boxes:** 1 in ICML and 7 in ICLR. All were present before this round.
- **Fixes of 2026-12-11 (after an audit of `5022b3c`).**
  - `verify_paper_numbers.py` stopped with a missing-file error on a clean checkout: the new check of
    the exact field at ε = 10⁻⁴ read the three gitignored seed draws. It now reads g and A from
    `results/paperA_e7_20261203/offsupport_sscd/draw_geometry.json`, written by
    `scripts/theory/paperA_draw_geometry.py`. Where the draws are present it checks their hashes
    against that file and measures g and A again. With `PAPER_A_TEX` set it now also parses the
    conference version's tables. New checks: the text's |a_i| ≤ 52, and that the negative-prompt
    and finite-cutoff tables print every row of their JSON files.
  - `build.py`: the default run builds every target, in an order that puts `supp_A` after the four
    builds it checks. A paper reaches `submit/pdf` only after its leak scan passes, together with a
    record of the hashes of its sources. `supp_A` stops unless `A_icml_conf` and `A_icml` are builds
    of the current sources by that record, and it scans `extended_version.pdf` again.
  - The audit found identifying material in the supplements, which the build now rewrites or leaves
    out:
    - a lab path with a user name, inside a NumPy string array of
      `spectral_orientation/atoms_cfm.npz` (NumPy's build configuration);
    - a pip path with a user name and an editable install from a personal GitHub repository, in
      three `environment.txt` files;
    - the repository's name, which leads to the authors' public repository;
    - the ids of git objects of that repository, in three `code_commit.txt` and three
      `code_diff.patch` files of `supp_A`; they are replaced by zeros, and the README says so;
    - in `supp_B`, two working notes in Vietnamese, one of which names a compute server, now left out, and a
      lab path in `run_e1e2.out`;
    - the local time zone in the dates of the PDFs, now written in UTC.
  - The supplement scan reads the name of every file and the text of every file and of what it holds
    packed: zip and `.npz` members to four levels, gzip, bzip2 and xz content, the strings of NumPy
    arrays, PNG text chunks, and text in UTF-8, UTF-16, UTF-32 or Latin-1. It reads the bytes of every
    file and member for machine paths and user names, the text and metadata of every PDF, and
    checks every hexadecimal token against the repository's git objects. A member that cannot be
    read fails the build. Paper B's supplement must not name paper A. Twenty-nine planted leaks,
    one per rule and format, are all caught.
  - Staging links are not packed. The arXiv zip no longer carries `main.pdf`, `main.log`, `main.blg`
    or `refs.bib`. The build reads git's state with `git status --no-optional-locks`, which leaves
    the index as it is.
  - A clean checkout of `5022b3c` with these fixes builds `supp_A` with 1593 files in an 86.7 MB zip
    and `supp_B` with 1457 files in a 73.2 MB zip; the nine paper PDFs are byte for byte those of
    `5022b3c`.
- **Numbers.** `scripts/checks/verify_paper_numbers.py`: 1629 of 1629 checks pass on main_conf.tex
  and 1630 of 1630 on main.tex (1470 of 1470 before the GPU pass). Since the fixes of 2026-12-11
  the counts are 1643 and 1644 where the seed draws are present, and 1634 and 1635 on a clean
  checkout, which reads their geometry from `draw_geometry.json`. The GPU pass added about 160
  checks: every printed S22, S23 and S25 number against `results/nonmember_controls_20261210/` and
  `results/cifar_composition_neardup_20261210/`, including the handoff certificates, the
  tight-tolerance classes, and the thresholds at which each midpoint is a copy of both. It also
  checks the new wording. Earlier checks:
  - every row of `table2_per_seed.json` is printed in Table 19;
  - the B = 2 and B = 3 per-seed cells;
  - the new §7 wording of the B = 3 seeds;
  - the R11 control from the six S10 run files (h = 4 and h = 6): the exact field's zero
    off-support fraction, the steps 0.005 and 0.02, the RK4 arm and its stability bound, the
    change of at most 0.008 at twice the step, and the same nearest image for at least 0.97 of the
    samples;
  - the second pass's SSCD counts (389 and 622 of 2304) and its cutoff.
- **Changes of 2026-12-12 (after the author's check).** Three follow-up patches, applied in this
  order on top of the fixes of 2026-12-11; each touches both sources:
  - `numbers_sscd_s25.patch`: one value per SSCD number. The text keeps the stored values, which
    were computed on a GPU, and adds that on a CPU their third decimal can differ, which can also
    reorder pairs whose cosines differ by less than 0.001. It therefore no longer names the most
    similar pair of the seed-0 draw (1491/1514 on the GPU, 482/1596 on the CPU) and gives only the
    largest cosine, 0.805. The bound on the distinct-pair midpoints' cosine to the farther image
    is now 0.81 (the largest value is 0.8019), in the Limitations and in App. F.2. A new check
    tests that bound against the run's JSON.
  - `s23_wording.patch`: App. F.1 no longer says that at cosine 0.608 "the floor does not explain
    it alone". It reports that 23, 20 and 19 test images clear the floor and none of them is
    nearer the pair average than either endpoint, against 0.235 and 0.251 of the samples, and
    that so few test images do not support a comparison.
  - `r12_r2_text.patch`, with text approved by the author:
    - R12: a new paragraph of App. C.5, "Guidance that starts at a time t₀". For coefficients in a
      bounded set the fields are Lipschitz in x uniformly on [0, t₀], so the flow map to t₀ is
      bi-Lipschitz. On [t₀, 1) the field is that of the schedule w′ equal to 0 on [0, t₀) and to
      the given schedule after, which Theorem 5.2(c) admits; its null exceptional set is carried
      onto the one at t₀ by its bi-Lipschitz flow, and the preimage of that set at time 0 under the
      given flow is null. The A.1 item points to it. (The last sentence was rewritten on 2026-12-12
      to name w′; the argument is unchanged.)
    - R2: the h → 0 sentence of App. F.2 now says that {x₀ : |εx₀| = 0.05} is Gaussian-null and
      that the fraction tends to 2Φ(0.05/ε) − 1 by dominated convergence.

  With the seed draws, 1648 checks pass on main.tex and 1647 on main_conf.tex; without them,
  nine fewer are expected (1639 and 1638), as before. Every A build keeps its page count
  (ICML submission 87, extended ICML 93), and pages 1–12 of the ICML submission are
  text-identical, since its R12 item sits in App. A.1. `supp_A` has 1595 files in a 92.0 MB zip.
- **Concordance.** `scripts/checks/make_concordance_A.py --check` reports "concordance up to date".

## For the author: needs your check or your answer

1. **R12, coverage of guidance before t₀.** The text now argues as follows:
   - The exact fields, and any fixed combination of them, are Lipschitz on [0, t₀]. So the flow
     map to t₀ preserves null sets, for unconditional sampling (w = −1) and for opposite guidance
     alike.
   - From t₀ the schedule is one of Theorem 5.2(c).
   - Under hard conditioning, the time-dependent extension in App. C.5 "starts at any t₀".

   This is a short new argument in prose, not a changed theorem. Please confirm that it is
   correct as stated, in particular that Theorem 5.2(c) applies to a flow started at t₀ from an
   absolutely continuous law.

   *Status (2026-12-12): confirmed by the author. Uniform Lipschitz continuity on [0, t₀] and the
   junction at t₀ are now written out in App. C.5.*
2. **R2, the h → 0 sentence in App. F.2.** The sentence reads: "As h → 0 at fixed ε the priors tend
   to the hard ones, and on [0, 1 − ε] the fields are Lipschitz in x uniformly in h (the posterior
   mean of finitely many atoms has Jacobian t/(1−t)² times a covariance), so the flow tends to that
   of the hard average ½(v_a + v_b), which at t = 1 − ε is at εx₀ by (5); the fraction therefore
   tends to 2Φ(0.05/ε) − 1." Please check this argument.

   *Status (2026-12-12): confirmed by the author. The sentence now names the Gaussian-null set
   and dominated convergence.*
3. **R6, the wording "null preimages of Lipschitz graphs"** for the cone estimate of Theorem C.14.
   Please check it against your proof.

   *Status (2026-12-12): kept.*
4. **Table 1, new wordings.** "finitely many endpoints (Liu & Zuazua, 2026)" for two-field
   combinations under hard shared labels. "charges a two-class tie" (also used in §1) for the
   class-label average and the conjunction.

   *Status (2026-12-12): kept.*
5. **Limitations, scope of schedules (new wording, both sources).** A reader will take the
   complement of the excluded classes as covered. With positive priors that complement is: a
   bounded, state-independent schedule that, after some fixed t₀ < 1, is of bounded variation and
   either constant or outside (−1, 0). The argument behind it:
   - constant near 1: Theorem 5.2(a);
   - in [0, w̄] near 1: Theorem 5.2(c);
   - ≤ −1 near 1: Theorem 5.2(c) with p and q interchanged, since (1+w)v_p − w v_q =
     (1+w′)v_q − w′v_p with w′ = −1 − w ≥ 0;
   - a schedule of bounded variation cannot alternate infinitely often between [0, ∞) and
     (−∞, −1] near 1, since each switch is a jump of at least 1;
   - before t₀: the A.1 argument (the fields are Lipschitz on [0, t₀], so the flow map preserves
     null sets), applied to a bounded measurable weight.

   None of this is written as a proof in the paper. Please confirm the sentence, or tell us to
   revert to a shorter, more conservative wording.

   *Status (2026-12-12): kept.*
6. **ICLR page limit.** The ICLR submission's main text ends on p10, as before this round. Please
   check it against the ICLR 2027 limit if A goes there.

7. **S23, what the pair-average statistic shows (new interpretation, App. F.1, both sources).**
   The text now says:
   - Being nearer a pair average than either image "is common for an image far from both".
   - At cosine 0.5 the contrast with the test images "comes from the floor".
   - At 0.608 the floor "does not explain it alone".
   - "This does not show that they are composites of two records."

   The extended version's §7 and A.4 add: "the statistic shows proximity to a pair average in
   descriptor space and does not show that the samples are composites of two records".

   This reading is ours, from the factorisation in summary item 10. It is not a theorem. At
   0.608 the comparison rests on 19 to 23 test images per draw, and we do not interpret why none
   of them is nearer the average. Please confirm the reading, or tell us to report only the
   numbers.

   *Status (2026-12-12): the 0.608 sentence now reports the numbers only (see "Changes of
   2026-12-12"). The reading at cosine 0.5 and the "not composites" caveat are kept.*
8. **S22, the name and reading of the test.** The 1-in-3 nearest-neighbour test is now "the
   memorisation test of Yoon et al." in App. F.1. Elsewhere it is "a (nearest-neighbour)
   memorisation test", and §7 of the submission defines it in place. The non-member paragraph
   concludes "failing it does not make an image new". Please check that the attribution to Yoon
   et al. matches how you use their criterion.

   *Status (2026-12-12): kept. The text's "at most 1/3" for a memorised image matches the code,
   which calls an image off-support when d₁ > d₂/3; a strict inequality would differ only at
   exact ties.*
9. **S25, the design of the near-duplicate run.** The draw has no near-duplicates. So each
   instance adds one image to the seed-0 draw, the near-duplicate partner of an image already in
   it (N = 2001), and keeps the same 512 sources and settings, with B = 1 set by the bandwidth.
   Please confirm that this is the experiment you want, rather than, for example, replacing an
   image so that N stays 2000. The A.1 conclusion is unchanged in kind. The exact composite does
   send sources to a midpoint that a copy descriptor calls a copy of both. At 32 × 32, though, the
   same descriptor also calls six of the eight distinct-pair midpoints copies of both at the
   calibrated thresholds. It separates them only at the 99.9% quantile, which the extended
   version states.

   *Status (2026-12-12): N = 2001 is kept. A matched-size control (N = 2000) would need a new
   GPU run and is not done.*
10. **The 8-page §7 sentence on the baseline.** For space it reads "…against 0.002 of held-out
    images, which lie farther away." The reversal without the floor and the "not composites"
    caveat are in App. F.1 only. Two verifiers judged this not misleading. If you want the
    caveat in the main text, a line has to be cut elsewhere in §1–§9.

    *Status (2026-12-12): kept.*

## Not done in this round

- **Should-fix items.** S1–S5, S7, S9–S21, S24 and S26 were not addressed, apart from these
  partial changes:
  - S6: the wrong A.1 cross-reference is fixed.
  - S8: the appendix sketch now carries the Theorem 5.2 heading.

  S22, S23 and S25 are done (see "Should-fix items made with new runs"). S12 and S13 are text
  corrections, and need no run.
- **No further GPU run is pending** for this panel.
