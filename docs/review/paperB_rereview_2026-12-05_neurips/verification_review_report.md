[LEGACY-NO-CONTRACT]
# Verification Review Report

Paper B re-review, NeurIPS track. Round id `paperB-rereview-2026-12-05-neurips`. Phase 2B (claim matching, letter revealed). Explicit legacy mode (`ARS_RE_REVIEW_LEGACY=1`), three-gate discipline kept. Machine-readable counterpart: `phase2b_traceability.json` in this folder. Its `sidecar` object validates against `shared/contracts/re_review/legacy/v1_0/traceability.schema.json`; `legacy_extensions` holds what the schema has no field for.

## Judge Record (#539)

- **Verification judge**: claude-opus-5-5 (session family Claude). Phase 2B runs as the Journal-Fit Reviewer (`EIC` wire label) / synthesizer-function integration call.
- **Round-1 panel provenance**: closed invalid form. Status `invalid`, reason `absent`: the Round-1 carrier was never built, and the builder hash mismatch (pinned `CONTRACT_SHA256` matches no shipped contract) is recorded in `paperB_panel_2026-12-03_neurips/editorial_decision.md`. Artifact SHA-256, normalized-manifest SHA-256 and execution-topology SHA-256 are not available. All six axes are `unknown`.
- **Blind cross-model pass**: not_configured. The run-level same-family disclosure below applies.
- **Pre-committed criteria**: `11a0224c411ffdc2089fd867b2aeeea1514563bf9d2208c2c70a6b2f761f40ef`. This is the raw-file sha256 of `phase1_precommitment.md`, checked with `sha256sum` before use. The legacy Phase-1 output is markdown, so there is no JCS hash. The Phase-2A file (`phase2a_verdicts.md`) sha256 is `2bd135f59b06a5ed6bae228d9339fb3b730337af019a5d736e99b7682a4fadeb`, also checked before use.
- **Prompt/rubric surfaces**: `academic-paper-reviewer/references/re_review_mode_protocol.md`, used for: § Three-Gate Orchestration / Phase 2B and its relaxation-boundary table; § Decision Derivation steps 1-3; § Commitment Ledger Verification; § Re-Review Output Format; § Judge Provenance. Archived legacy contract `shared/contracts/re_review/legacy/v1_0/traceability.schema.json`.
- **Reviewer configuration**: `round1_cards_reused`. The target cycle moved from NeurIPS 2026 to NeurIPS 2027 when the author confirmed it, which is what Round 1 (R1) itself asked for. The venue family (NeurIPS main track) did not change, so the frozen cards are unchanged.
- **Routing**: `card_mapped`, with one disclosed deviation. The Round-1 roadmap Source cells use seat names plus finding numbers (Methodology/Domain/Perspective W<n>). These were mapped to R1/R2/R3 through the Round-1 letter's seat key, not through the strict §10 token grammar. A strict-grammar replay would give `[ROUTING-DEGRADED: unmapped labels — all items unparsed]`.
- **Apply-report chain**: `not_run_no_reports`. This is legacy: there are no patch or apply reports, because the revision was done outside the ARS revision pipeline. The input manifest, the machine-form Revision Roadmap, the author-adjudication sidecar and the revision-evidence bundle are all **absent**, and no hash for them is invented. G0 cannot be evaluated in legacy mode and was not applied.
- **Evidence seen by the judge**:
  - Phase 2B: the Phase-1 and Phase-2A artifacts (fenced data); the Response to Reviewers (`paperB_panel_2026-12-03_neurips/revision_response.md`, UNTRUSTED); `manuscript_revised.txt`, `manuscript_original.txt` and `revision_diff_tex.patch` for targeted checks; `paper_mechanism/main.tex`; the text layers of two figure files (`paper_mechanism/figures/fig_swap.pdf`, `fig_test_idea.pdf`), used to check the letter's S10 claim; the Round-1 `editorial_decision.md` and `eic.phase2.md`.
  - Deviations: there is no Revision Roadmap in Schema 7 machine form (the markdown roadmap table was used), and there are no apply reports.
- **Judging budget**: Phase 2B was one integration call of roughly 30 tool calls (about 200k input tokens: protocol, schema, Phase 1/2A, letter, targeted manuscript and source checks). It generated no manuscript text.

This verification round ran on the same model family that drove the revisions; over-optimization to this judge's latent biases is possible (Ren et al. 2026, arXiv:2607.13104 §8.1.2).

## Decision

**Major Revision** (`reject_recommended: false`). Fired rule: **B3**, because REV-R1 is NOT_ADDRESSED. No gate is pending and no floor applies.

## Revision Response Checklist

No verdict changed between Phase 2A and Phase 2B. The adjustment list is empty, and every final verdict equals its committed 2A verdict. Each letter pointer that could have moved a verdict was followed to the manuscript (see Quality Assessment). None led to manuscript evidence that satisfies a Phase-1 operationalization the 2A reading had missed.

### must_fix — Required Revisions

| Transport ref | Original Review Comment | Author triage | Author's Claim | Response Status | Revision Location | Verified? | Cross-model (#539) | Quality Assessment |
|---|---|---|---|---|---|---|---|---|
| R1 | Resolve the venue/cycle timeline and re-audit prior versus concurrent work | not recorded (no author-adjudication sidecar, legacy) | Venue is NeurIPS 2027. All 2026 works are treated as prior work, and no "concurrent" wording remains. The footer stays NeurIPS 2026 until the 2027 style file is released. "Location: response only; related work unchanged in classification wording." | NOT_ADDRESSED | absence: footer (txt l.53) still reads "NeurIPS 2026"; no prior/concurrent classing in §2 (l.81-114) or A.2 (l.569-663) | ❌ No | not_configured | The claim matches the manuscript: the letter itself puts the classing in the response only. (a) The footer names NeurIPS 2026, which is inconsistent with references dated Oct-Nov 2026. (b) Nothing in the manuscript classes the references. (d) The letter's venue (NeurIPS 2027) does not match the footer. The user-confirmed fact that the 2027 style is unreleased explains (a) and (d) but does not satisfy them. No admissible basis applies: letter-only classing cannot carry `author_pointer_located_evidence`, and it does not rebut the finding on the merits. The 2A verdict stands. |
| R2 | Make the control the primary contribution; present the public-model equality as the expected outcome under non-memorisation; move the emphasis to the subset and 2000-image models | not recorded (no author-adjudication sidecar, legacy) | Done. The contributions lead with the held-out test, then the subset models, then "an expected null, checked". There is a new related-work paragraph and a paragraph "The public model: an expected null". | FULLY_ADDRESSED | §1 l.56-66; §2 l.95-102; §4.2 l.183, l.202-205 | ✅ Yes | not_configured | The claim is consistent with the manuscript; the letter's "Section 5.2" is §4.2 of the reviewed build. Adequately addressed against the committed evidence criteria. |
| R3 | Show the control's bite on prior work (re-run one prior protocol with an unseen reference), or remove claims that prior readings are corrected | not recorded (no author-adjudication sidecar, legacy) | Done, first branch. The Dodson et al. exchange is re-run (92.2% against ≤0.2%), and the hybrid sampler is read on Bertrand et al.'s axis (58% against 58% at t=0.67). | FULLY_ADDRESSED | §4.2 l.237-248; Figure 3(c); App. F l.1499-1502 | ✅ Yes | not_configured | The claim is consistent: l.237-248 carry these numbers, so Branch A is met. The advisory tension with A.2's "not a like-for-like comparison" (recorded at 2A) is decision-inert. |
| R4 | Retitle and reframe the abstract around the control and its result; state dataset and model scope | not recorded (no author-adjudication sidecar, legacy) | Retitled "Copying or Just Converging? ...". The abstract names the dataset, model, sampler, both recipes and the scope. | FULLY_ADDRESSED | Title; Abstract l.1-19 | ✅ Yes | not_configured | The claim is consistent. Adequately addressed. |
| R5 | Connect Theorem 4.1 to the data ..., or move it to the appendix; rephrase §4 l.169-170 as a statement about the theorem | not recorded (no author-adjudication sidecar, legacy) | The theorem moved to Appendix A unchanged. It is no longer a listed contribution, and the one remaining sentence says no experiment tests it. | FULLY_ADDRESSED | §1 l.67-69; §3 l.123-126; App. A.4 l.744-745; §5 l.293-294 | ✅ Yes | not_configured | The claim is consistent (Branch B). Adequately addressed. |
| R6 | Name the training-recipe difference in the abstract and scope every memorising-versus-public contrast ...; recipe-matched run recommended | not recorded (no author-adjudication sidecar, legacy) | Done with a new recipe-matched 50000-image model. The contrast is scoped to these models, and one run per recipe is stated. | FULLY_ADDRESSED | Abstract l.8-19; §4.2 l.192-201; Table 1 bottom row | ✅ Yes | not_configured | The claim is consistent. The 2A advisory on the training adequacy of the recipe-matched model is not answered by the letter (decision-inert). |
| R7 | Report paired seen-minus-unseen differences ... with paired bootstrap intervals over latents and a pre-justified equivalence margin; put them in Table 3 | not recorded (no author-adjudication sidecar, legacy) | Done. Table 1 gives Δ with paired 95% intervals at s=1 and s=5, and the appendix gives intervals "at every level and criterion". The sameness wording is replaced, and no equivalence margin was fixed in advance. | PARTIALLY_ADDRESSED | Table 1; §4.2 l.202-204; §5 l.259-261; App. F l.1456-1465 | 🟡 PARTIAL | not_configured | The claim is partly overstated: the appendix gives s=5, 2, 1 and 0.5, then "narrower below", and covers the criteria only as a log-ratio summary. The letter confirms there is no margin. Residual: should_fix. |
| R8 | State in the main text, next to Table 3, that the pre-stated readings at s = 1 and 0.5 did not hold; mark the s = 5 and landing contrasts as exploratory | not recorded (no author-adjudication sidecar, legacy) | Done. §4.2 states both readings and that neither held, and Table 1 marks s=5 and landing with †. | FULLY_ADDRESSED | §4.2 l.166-172; Table 1 caption; §5 l.264-266 | ✅ Yes | not_configured | The claim is consistent. Adequately addressed. |
| R9 | Quantify reference-subsample variance for the public model's seen arm (five disjoint folds) and label every public-model number with its reference density | not recorded (no author-adjudication sidecar, legacy) | Done with new runs (Table 2 rows 1-5). "The main text compares arms only at equal density". | PARTIALLY_ADDRESSED | Table 2; §4.2 l.206-211; App. F l.1511-1513 | 🟡 PARTIAL | not_configured | The claim is contradicted at l.231-236. The fixed hand-over compares 200-per-class training images with the 1000-per-class test set and draws a conclusion, and the mismatch is stated only in the appendix. Residual: should_fix. |
| R10 | Report per-run values and between-run spread, separate subset seeds from training seeds, and phrase the scaling claim as an observation on these runs | not recorded (no author-adjudication sidecar, legacy) | Done. Per-run values are given, and a second 2000-image run ("another subset and seed") reproduces the first. | PARTIALLY_ADDRESSED | Table 1; §4.2 l.199-201, l.262-264; App. F l.1473-1475 | 🟡 PARTIAL | not_configured | The claim is consistent but says nothing about seed values. Subset and training seeds of the two runs added in revision remain unstated (App. E l.1254-1260). Residual: consider. |
| R11 | Discuss disjoint-training-set and reproducibility evidence (Kadkhodaie et al. 2024; Zhang et al. 2024) in connection with the control | not recorded (no author-adjudication sidecar, legacy) | Done. A new related-work paragraph cites Kadkhodaie, Zhang, Sclocchi, and Wang & Vastola, "all verified on arXiv". | FULLY_ADDRESSED | §2 l.95-102; §4.2 l.204-205; Refs l.483-485 | ✅ Yes | not_configured | The claim is consistent. "Verified on arXiv" is an unverified author assertion. |
| R12 | Say that held-out comparison is standard in MI; state what the swap adds; present the nearest-image recommendation as a hypothesis | not recorded (no author-adjudication sidecar, legacy) | Done. Broader impact names the MI baseline, says what the swaps add and who can run them, and offers the distance as a hypothesis. | FULLY_ADDRESSED | Broader impact l.487-495; §2 l.108-113 | ✅ Yes | not_configured | The claim is consistent. Adequately addressed. |
| R13 | Restrict privacy-facing sentences to near-exact pixel copies; optionally rerun =L and landing under one feature-space similarity | not recorded (no author-adjudication sidecar, legacy) | Done, with the SSCD rerun (Table 2 rows 6-7). Broader impact limits the reading to pixel copies plus one feature space. | PARTIALLY_ADDRESSED | Table 2 rows 6-7; §4.2 l.211-213; Broader impact l.495-498; Abstract l.15-16 | 🟡 PARTIAL | not_configured | The claim is consistent on scoping but says nothing about the abstract. The abstract's "the same result" overstates SSCD half-landing of 1.44 against 1.31, numbers the letter itself quotes, and no paired interval is given. Residual: should_fix. |

### should_fix — Suggested Revisions

| # | Original Review Comment | Response Status | Notes |
|---|---|---|---|
| S1 | Limit §6 to what the main text reports or summarise the appendix experiments; move one compact panel of Figure 8 into the main text | NOT_ADDRESSED | Author explanation: "Figure fig:posterior now in the 9-page main text (Section 5.2); limitations refer only to content of the main text or name its appendix." **The manuscript and its source contradict this.** The figure is appendix Figure 11 (txt l.2558), and `main.tex` l.151-152 places it in the appendix "in every layout". §5 still discusses EXP-1, d ≤ 10 and inpainting. The explanation does not count toward the rate. |
| S2 | Report the state-argmax readout alongside =L in Table 3 and say in the introduction that the choice readout is largely the state's nearest image | PARTIALLY_ADDRESSED | The claim covers the §4.2 text only. There is no Table 1 column and no §1 sentence. Residual: consider. |
| S3 | Report seen and unseen half-landing and =L, and their paired differences, under all four on-atom criteria and both conventions | PARTIALLY_ADDRESSED | The claim ("four criteria × two conventions") is overstated. The appendix gives a prose summary with point ranges and no seen/unseen table. Residual: consider. |
| S4 | Upload the anonymised companion submission for the AC and state what is and is not shared | MADE_WORSE | Author explanation: "done differently (author decision): papers A and B are now independent". The disclosure was removed, and Lemma B.3 is kept as "which we state and prove here". The letter confirms the deletion was deliberate. It does not show that the overlap was removed at the source, so no scope_correction applies. This is the B5-class should_fix MADE_WORSE. |
| S5 | Add the missing compute and answer Q8 [Yes]; make the Q16 proof cross-check wording explicit | PARTIALLY_ADDRESSED | The claim is consistent. Q16 is done. Q8 stays [No] with the rationale "training wall-clock times are not recorded". Residual: should_fix. |
| S6 | Remove known test-train near-duplicates from the unseen reference and rerun the public-model control | FULLY_ADDRESSED | -- |
| S7 | Record hand-over distance and report landing conditional on it, or run the fixed-handed-state control | FULLY_ADDRESSED | The density caveat on the fixed hand-over is carried by R9. |
| S8 | Restrict the 2000-image clause of the contribution list to landing | FULLY_ADDRESSED | -- |
| S9 | Release the subset EDM checkpoints | PARTIALLY_ADDRESSED | The letter says "author must confirm" and asks the author to "confirm or revert". The release location is not named, and the text says "four" checkpoints although six models were trained. Residual: consider. |
| S10 | Use "nearest-reference agreement" for non-memorising models; reserve "choice" for on-atom endpoints | FULLY_ADDRESSED | The letter says the panel label "Choice" is unchanged. The current figure files and the PDF text carry "=L" instead, so the manuscript is ahead of the letter. |
| S11 | Rephrase the parameterisation-null attribution (consistency of any denoiser at bounded distance, not c_skip alone) | PARTIALLY_ADDRESSED | The appendix is fixed. The main-text echo (l.250-251) is unchanged. Residual: consider. |
| S13 | State the main-text theorem in EDM coordinates or give the coordinate change once in §4 | FULLY_ADDRESSED | -- |
| S14 | Scope "does not depend on the training set" to these readouts, state the comparison's resolution, and reconcile with MI results | PARTIALLY_ADDRESSED | The wording the letter quotes does not occur in the manuscript. The MI reconciliation (part 3) is neither claimed nor present. Residual: consider. |
| S15 | Add phase-transition and Gaussian-score accounts (Sclocchi et al. 2025; Wang and Vastola 2024) to §2 and Appendix A.2 | FULLY_ADDRESSED | The Wang & Vastola arXiv identifier is still unconfirmed. "Verified on arXiv" is an author assertion. |
| S16 | Scope the broader-impact audit implications to this setting; name guidance, duplication and latent models as untested | FULLY_ADDRESSED | -- |
| S17 | State the threat model and either soften the dual-use claim or add a per-sample TPR-at-low-FPR evaluation | FULLY_ADDRESSED | -- |
| S19 | Align checklist item 10's justification with the broader-impact statement | FULLY_ADDRESSED | -- |

**should_fix_addressed_rate** (over FINAL verdicts) = |{FULLY, PARTIALLY}| / |should_fix| = (9 + 6) / 17 = **15/17 = 88.2%** (≥ 80%).

### consider — Nice to Fix

| # | Original Review Comment | Response Status |
|---|---|---|
| S12 | State that class conditioning reduces to the per-class unconditional field; consider moving Props 3.1-3.2 and Thm 3.3 to the appendix | FULLY_ADDRESSED |
| S18 | Say who can run the exact-field audit and whether a k-nearest-neighbour approximation preserves the control | PARTIALLY_ADDRESSED (the letter's "k-NN approximation not tested" does not occur in the manuscript) |

### Commitment ledger (Kong A1)

This is legacy: there are no `commitment_extracted` lists, so the ledger is derived from explicit commitments in the letter. Commitment outcomes never produce adjustment records.

| Concern | Commitment | Evidence type | fulfillment_status | Rationale / note |
|---|---|---|---|---|
| R1 | Switch the footer to `neurips_2027.sty` once released | prose_edit | not-fulfilled | The 2027 style is unreleased. This is a user-confirmed fact, so a rationale is present and there is no COMMITMENT_GAP. |
| R1 | "All 2026 works are treated as prior work" | acknowledgment_only | fulfilled (in letter) | Orthogonal to the verdict, which requires classing in the manuscript. |
| S9 | Checkpoints "will be released with the paper" | prose_edit | partial | The sentence is present. The location is not named, and the letter says author confirmation is pending. |
| S5 | Training wall-clock times, Q8 [Yes] | methods_paragraph | explicitly-rejected-with-rationale | "training wall-clock times are not recorded" |

The S4 claim that the supplement no longer contains files naming paper A concerns the supplement, which is not an admissible input. It is unverified and not entered as a commitment.

## New Issues (Discovered During Revision)

This set was frozen at the Phase-2A `[EVIDENCE-COMMITTED]` and is reproduced unchanged. The sidecar carries the records byte-identical.

| # | Attribution | Severity | Location | Description |
|---|---|---|---|---|
| NEW-1 | regression | minor | Table 1 caption (txt l.253-254) | The Table 1 caption discloses the review history in an anonymous submission: 'Bottom rows, trained after the first round: a second 2000-image model ...'. A NeurIPS submission should not mention a prior review round, and the phrase means nothing to a fresh reader. |
| NEW-2 | regression | minor | Abstract l.9-11 (also l.302-304) | The new abstract and conclusion range for unseen landing, 'σ ≈ 0.15 to 0.23' for 'models trained here on 500 to 2000 images', leaves out the second 500-image model, whose unseen half-landing level is 0.14 in Table 1. The range should read 0.14 to 0.23. |
| NEW-3 | regression | minor | §1 l.63-64 | Contribution bullet 2 overclaims the replication behind the Table 1 numbers. The bullet says 'Paired intervals, two latent seeds and two 500-image training runs come with each number', but Table 1 is latent seed 0 only. The second latent seed (Table 18) covers only the seen arm of the five original models, not the unseen arms and not the two models added in revision, and the two 500-image runs apply only to the 500-image numbers. |
| NEW-4 | previously_missed | minor | §4.1 l.154-155 against §4.2 l.187 | Off-atom ('new') shares for the same subset models are quoted from different, unlabelled sample sets. §4.1 gives the 2000-image model '50.1% off-atom' and the first 500-image model '41 of 1000 samples (4.1%)'. Table 1 'new' and §4.2 give 0.472, '47%', 0.038 and 0.042 (the 500 swap latents), while the intro and abstract say 'half'. Nothing tells the reader that these come from 1000-sample runs against 500-latent swap runs. |

### Post-letter observations (decision-inert; next-round seed)

1. **R1.** One Phase-1 partial pattern is "the classing appears only in the response letter". The letter now matches it ("Location: response only"). No admissible basis can carry a letter-only change: `author_pointer_located_evidence` and `scope_correction` need manuscript anchors, and `valid_rebuttal` lands only on FULLY_ADDRESSED and needs a rebuttal on the merits. If it could be booked, the residual (manuscript classing plus footer) would be the whole acceptance criterion, graded must_fix, and B4 would still give Major Revision. The decision does not hinge on this point.
2. **R1.** Fact confirmed by the user: the target is NeurIPS 2027 and its style file is unreleased, so the build uses `neurips_2026.sty`. `main.tex` l.7-12 and l.25-27 carry the swap instruction. Parts (a) and (d) are externally blocked until the file exists. Parts (b) and (c) can be met now.
3. **S4.** The removal of the disclosure was deliberate, but Lemma B.3 is retained. Next round: check whether paper A still contains the lemma, and what the NeurIPS 2027 dual-submission policy asks for an overlapping concurrent submission.
4. **The letter describes an earlier build.** It is dated 2026-12-03 and reports "56 pp, main text ends p. 8" and "Section 5.2". The reviewed build is 59 pp, with the main text ending on p. 9 and the results in §4.2. The S1, S10, S14 and S18 claims do not match the reviewed text.
5. **S10.** The manuscript is ahead of the letter: the label reads "=L", not "Choice".
6. **S15/R11.** The Wang & Vastola identifier doubt (arXiv:2412.09726 against arXiv:2311.10892) is unresolved. Run a citation check.
7. **NEW-3 context.** The letter's experiment table says "latent seed 0, 500 samples each", which is consistent with the frozen NEW-3 reading.
8. **S9.** The release sentence lacks confirmed author authority.
9. **R6.** The training adequacy of the recipe-matched 50000-image model (10 Mimg, about 200 epochs, with no sample-quality or convergence check) is not addressed.

## Decision Rationale

**Step 1, gates.**
- G0 is not evaluable in legacy mode: the manifest is absent, and this is recorded, not invented.
- G1 passes. No row has `final_verdict != phase2a_verdict`, and the adjustment list is empty.
- G2: nothing is pending. There are no dissents, no cross-model rows (not configured), no escalation exceptions and no reapplications.

**Step 2, base decision (first match).**
- B1 does not fire. No must_fix item is MADE_WORSE with critical severity (all driving severities are major), and every regression is minor.
- B2 does not fire. Only 1 of 13 must_fix items (7.7%) is NOT_ADDRESSED or MADE_WORSE, below the 50% threshold.
- **B3 fires** on REV-R1, which is NOT_ADDRESSED. The base decision is **Major Revision**, without `reject_recommended`.

**Step 3, floors.** There are no approved escalation exceptions, so the decision state is **Major Revision**.

Context, which does not change the decision:
- The Major comes from one item alone, R1 (venue/cycle).
- No must_fix PARTIALLY item has a must_fix residual. R7, R9 and R13 have should_fix residuals, and R10 has a consider residual.
- If R1 were fully addressed, the first match would be B5, giving **Minor Revision**. Several B5 triggers are present: must_fix PARTIALLY items with should_fix or consider residuals, the S4 should_fix MADE_WORSE, and the three minor regressions (NEW-1..3).
- should_fix_addressed_rate is 88.2%, which does not trigger B5 on its own.

## Residual Issues (If Any)

These are listed in order of decision weight. Suggested acknowledged limitations are marked as such.

1. **R1 (must_fix; this alone drives the Major).**
   - Add one sentence to §2, or a footnote, stating that every cited work, including the 2026 preprints up to November 2026, predates the NeurIPS 2027 submission and is treated as prior work. Name Dodson et al., Kaiser and Kollmann, Liu et al. 2026 and Sesmat et al.
   - Give Sesmat et al., currently only a passing citation in the intro (l.27), one sentence stating their claim and the paper's difference from it.
   - Swap in `neurips_2027.sty` as soon as it is released (`main.tex` l.25-27).
   - Until then, the footer mismatch, parts (a) and (d), is externally blocked. The user may choose to record it at the Stage-3' checkpoint as an acknowledged, time-bound limitation. This report does not book it.
2. **R7 (should_fix residual).**
   - Either state an equivalence margin fixed from an external quantity, for example a stated fraction of the 2000-image model's seen-minus-unseen =L gap at s = 5 (+0.266), and check the intervals against it.
   - Or keep "no difference detected at a resolution of about 7 points" and drop any implicit equivalence reading.
   - Add a paired interval for the half-landing level to Table 1. Give s = 2 and 0.5, or a compact "all levels" row, in the main text.
3. **R9 (should_fix residual).** At l.231-236, state that the fixed-hand-over sets differ in density (200 against 1000 per class). Alternatively, rerun with a 200-per-class test subset.
4. **R13 (should_fix residual).**
   - Replace the abstract's "give the same result" (l.15-16) with a scoped wording, for example "give no training-set-specific landing in pixel space, and a small seen-higher difference in SSCD feature space (half-landing 1.44 against 1.31)".
   - Report paired intervals for the SSCD readouts.
5. **S4 (should_fix, MADE_WORSE).** Restore a neutral disclosure. For example: "Lemma B.3 and the background results of Appendix A.3 also appear in an anonymous concurrent submission, which is supplied to the AC; the experiments and Theorem A.4 do not." Supply that submission. If paper A no longer contains the lemma, state instead that no concurrent submission shares content.
6. **S1 (should_fix, NOT_ADDRESSED).** Do one of the following:
   - Put one compact posterior-concentration panel in the main text, for example as an inset in Figure 2.
   - Cut the §5 limitations to main-text content, removing EXP-1, d ≤ 10, inpainting and the transfer theorem.
   - Add a two-sentence summary of those appendix experiments to the main text.
7. **S5 (should_fix residual).** Add the synthetic and U-Net compute, plus the compute of the two models trained in revision. If wall-clock times were not recorded, give GPU-hour estimates with their basis. Otherwise keep Q8 [No] as an acknowledged limitation.
8. **Consider residuals.**
   - R10: state the subset and training seeds of the second 2000-image and the 50000-image runs in Appendix E.
   - S2: add a state-argmax column to Table 1 and one sentence in §1.
   - S3: add an appendix table with seen and unseen values per criterion and convention.
   - S9: name the release location, and say "six" or list the checkpoints.
   - S11: reword l.250-251, for example to "as the null field c_skip x does".
   - S14: add one sentence noting that known MI train/held-out signals on CIFAR-10 diffusion models are below the stated resolution or concern a different readout.
   - S18: state that a k-NN approximation was not tested.
9. **Regressions (minor).**
   - NEW-1: delete "trained after the first round" from the Table 1 caption.
   - NEW-2: correct the range to "σ ≈ 0.14 to 0.23" in the abstract and conclusion.
   - NEW-3: rephrase bullet 2, for example "Paired intervals come with each number; a second latent seed (seen arm, original models) and two 500-image runs are in Appendix F".
10. **Previously missed (minor, decision-inert).** NEW-4: label which sample set each off-atom share comes from, 1000 samples or the 500 swap latents.
11. **Response letter.** Update it to the reviewed build (59 pp, §4.2). Correct the S1, S14 and S18 claims, which the manuscript does not bear out, and the S10 claim, which understates the manuscript. Have the author confirm or revert the S9 release sentence.

[MATRIX-COMMITTED]
