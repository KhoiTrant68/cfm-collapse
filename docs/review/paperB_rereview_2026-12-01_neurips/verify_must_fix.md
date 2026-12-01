# Verification of Required Revisions R1–R13 (Paper B, NeurIPS 2026 revision)

Mode: journal re-review, legacy (no contract). Evidence: `revised_manuscript.txt` (NeurIPS line numbers) compared with `original_manuscript.txt`. Planned or promised work gets no credit.

Page check: the main text runs from p. 1 to p. 9. "7 Conclusion" (l. 296–318) ends on p. 9 and References start on p. 9 (l. 319). The first figure is Figure 1 (p. 2, the choice-versus-landing swap figure).

## Verdict table

| Transport ref | Verdict | Revised location | Quote (revised) | Residual gap |
|---|---|---|---|---|
| R1 | NOT_ADDRESSED | §6 Scope of the experiments, p. 9, l. 273–275; App. A.7 (iii), l. 762–763 | "The swaps use one latent seed and 500 samples per model. They leave out the 2000-image model, on which half of the samples land" | No swaps on the second 500-image or the 2000-image model, no second latent seed, no between-model spread. Only listed as planned item (iii). |
| R2 | NOT_ADDRESSED | §6, l. 271–273; App. A.7 (v), (vii), (viii), l. 766–775 | "The EDM experiments use one dataset, three fully trained subset models … the public model and a deterministic sampler." | No second dataset, no second sampler or flow-matching model, and no transfer or feasibility paragraph for latent or text-conditioned diffusion (a search finds none). |
| R3 | FULLY_ADDRESSED | Abstract l. 8–9; Contributions l. 46–51; §2 Collapse times l. 73–80; App. E "Choice and the exact posterior" l. 1099–1120, Fig. 8 | "this level is close to where the exact posterior at noised test images concentrates" (l. 8–9); "we do not claim it as new" (l. 78) | Met. Minor: the abstract sentence reads as covering all three models, but App. E says the 1000-image model "lags its posterior" and the 500-image model's level "is not resolved" (see new issue N6). |
| R4 | PARTIALLY_ADDRESSED | §1 l. 38–44, Contributions l. 52–54; §4 l. 136–137 | "The theorem explains the measurement; the measurement does not test it." (l. 43–44) | "Main result" is gone and the theorem is now the third contribution, behind the intervention. It is still not positioned against cited classical perturbation or vanishing-perturbation results, and no such citation was added. Option (b) was not done either. |
| R5 | NOT_ADDRESSED | §6 l. 275–279 (sentence unchanged from the original); Abstract l. 9–11; Contributions l. 46–48; §7 l. 310–312 | "the contrast between them is therefore not a contrast in training-set size alone" | No within-recipe or recipe-crossed comparison: exact→net on the 2000-image model and an augmented subset model were not run. The abstract, contributions and §7 Implications still frame the contrast as memorising versus public model without a recipe qualifier. |
| R6 | FULLY_ADDRESSED | pp. 1–9; Fig. 1 p. 2; Tables 1–3 pp. 6–8 | "Figure 1: The trained sampler chooses its image early and lands late (EDM on CIFAR-10)." | Met: 9 pages in the NeurIPS template, result figure first, Tables 1–2 plus the Table 3 robustness summary in the main text. The old §5.1, Algorithm 2, the Heun certificate and most of §5.4 moved to App. A.4–A.6. Cut side effects are listed under N1–N4. |
| R7 | FULLY_ADDRESSED | Abstract l. 10–12; Contributions l. 47–48; §5.2 Reading l. 237–240; §7 l. 304–306; Table 3; App. Tables 14–15 | "lands half of its samples only after half of its images are chosen, from a swap level between s = 0.148 and s = 1.132 depending on the copy criterion" | Met as written: no "σ ≈ 0.5" or "t = 0.67" in the abstract or conclusion. Caveats: (i) the threshold-free summary is the quartile table of d1/d2 (Table 15), which was already in the original and is not cited from the main text, and no AUC-type summary over s was added; (ii) App. A.2 l. 581 still says "lands half of them only when the swap comes at s = 0.5 (t = 0.67)" (N5). |
| R8 | PARTIALLY_ADDRESSED | §5.2 Reading l. 235–237; Table 3 (rows "d1/d2 < 0.9", "samples kept"); App. Table 13 | "On the other samples the share is at least 0.97, but on the public model they are only 23 of 500." | Mostly fixed: removed from the abstract, Wilson intervals given (public 1.000 [0.857, 1.000], n = 23/133/488 in Table 3). The occurrence in the text gives n only for the public model and has no interval. Its 0.97 minimum comes from the geometric-mean subgroup values in Table 13 (1000-image 0.970 [0.951, 0.985]), which Table 3 does not show, since Table 3's subgroup row is nominal-only with a minimum of 0.992. |
| R9 | PARTIALLY_ADDRESSED | App. E "Compute" l. 1068–1072; Reproducibility statement l. 486–501; Checklist Q5 l. 1381–1383 | "The weights of the subset models are not part of the supplement." (l. 1383) | Compute was added, but only in App. E: GPU type, Mimg and batch size per training run, with no wall-clock or GPU-hours; about 4.3 min per swap sweep. The reproducibility statement lists neither released checkpoints nor per-sample swap outputs, and the checklist says the checkpoints are not released. |
| R10 | PARTIALLY_ADDRESSED | Abstract l. 6–8; §5.2 l. 233–235; §7 l. 300–301 | Abstract: "for 83% of samples or more on each of the three swapped models (one of them undertrained)"; §7: "(one of them undertrained; lowest point estimate 0.830, interval [0.804, 0.855])" | "On every model" is gone everywhere it carried the claim, and the swapped-model set is named. The abstract still gives no interval for the minimum (only the conclusion does). Contributions bullet l. 49–51 also drops "one undertrained" and the interval. |
| R11 | NOT_ADDRESSED | App. A.6 l. 712–727 and Table 6 (ϱ medians at σ = 0.585, 0.140, 0.023) | "The rise of ϱt to about 0.99 at the last step means that the data support landing to the off-atom criterion, not exact landing." | No statement of the EDM VP preconditioning effect: searches for precondition, skip, c_out, parameterisation and null find nothing relevant. No null-denoiser or matched-norm random-F control curves. |
| R12 | FULLY_ADDRESSED | §7 Implications l. 310–313 | "Swapping in the exact field at sampling time, at the levels where the image is chosen, does not stop a memorising model from copying … We have not swapped in any other field." | None. |
| R13 | NOT_ADDRESSED | §6 "A rival reading of the choice readout" l. 287–295; App. A.7 (ix) l. 776–779 | "It is planned and not run. Until it is, we read =L only as stated in Section 5.2" | No disjoint-reference-set or unrelated-network control result; the C1 rival is only acknowledged. The title ("Chosen Early") and the §5.2 heading "The image is chosen early" are unchanged, so the wording cannot be checked against a control outcome. |

Totals: FULLY 4 (R3, R6, R7, R12) · PARTIALLY 4 (R4, R8, R9, R10) · NOT 5 (R1, R2, R5, R11, R13) · MADE_WORSE 0 · CANNOT_VERIFY 0.

## Detailed notes

**R1 (EIC, R1).** The revision adds no swap runs. §6 restates the original gap word for word, and App. A.7 (iii) lists the missing reverse swaps as planned. §5.1 l. 185–186 still says "the second gives the same conclusions (Appendix E)". App. E only repeats the relative-error measurements on the second model (Table 12); it has no swap runs, so the sentence cannot extend the swap conclusions to it (N7).

**R2 (EIC, R3).** Breadth is unchanged. The planned items (v) CelebA-32, (vii) guidance and (viii) ImageNet-64/flow matching are only promises. R3's minimum remedy, a transfer and feasibility paragraph for latent or text-conditioned diffusion, is also missing. The only latent-space mentions concern Liu et al.'s schedule (l. 562, 579).

**R3 (EIC, R2).**
- Abstract: the correspondence is now in the abstract (l. 8–9).
- Introduction: it is in the contributions list (l. 51).
- Related work: §2 says "we do not claim it as new" and separates the exact-score picture from the network's late non-landing (l. 78–80).
- Contributions order: the list now leads with "Late non-landing from a chosen state" (l. 46).
- Per-subset comparison: App. E gives concentration levels per subset size (5000/class: 3.8, 2.0, 0.78; 100/class: 6.4, 3.3, 1.2; 50/class: 7.5, 3.8, 1.4) against the =L levels (public 2.5 and 0.95 [geometric-mean 2.8 and 0.76]; 1000-image 0.82; 500-image ≥ 5, unresolved).
- Biroli et al.: App. E distinguishes test-point concentration from Biroli et al.'s training-point collapse (l. 1116–1120).

The per-subset comparison was largely present in the original appendix already, but the acceptance criterion only asks that it be reported.

**R4 (EIC, R2).** Option (a) is half done. The label "main result" is gone (absent in the revision; the original had it at l. 46 and l. 457). The intervention is called "Our main evidence" (l. 28), and the theorem is framed as explanatory and untested (l. 43–44, 136–137, 306–307). The criterion also requires positioning against cited classical results. No classical ODE perturbation, comparison-lemma or Grönwall-type stability reference is cited for Theorem 4.1(b). "Grönwall" appears only as a proof ingredient (Table 5) and in a moved paragraph. Benton et al. is cited only for flow-matching error bounds. R2's "classical vanishing-perturbation lemma" objection is therefore not engaged.

**R5 (EIC, R1, R3).** Nothing new was run. The only qualification is the §6 sentence, which was already in the original and is quoted in the roadmap's evidence anchor. The abstract (l. 9–11), Contributions (l. 46–48) and §7 (l. 306, 310–312) present the contrast as memorising versus non-memorising without noting the recipe difference. The memorising model is trained without augmentation for 10 Mimg, the public one with augmentation for 200 Mimg.

**R6 (EIC, R1, R2, R3).** Main text: pp. 1–9 in the NeurIPS template. Figure 1 is the swap result (tiles plus a simplified choice/landing panel). Tables 1, 2 and a new compact robustness Table 3 are in §5.2, and the Limitations scope paragraph is kept. Moved material is in App. A (Overview figure, extended related work, §5.1 collapse → A.4, protocol/Algorithm 2 → A.5, relative error and Heun certificate → A.6, planned list → A.7). The S10 caveats are kept (l. 231–250).

**R7 (R1).** The abstract and conclusion give the criterion range 0.148–1.132, and the ordering claim ("only after half of its images are chosen") is stated as the robust part. Number checks against the appendix tables:
- Public model, half landing: Table 14 gives 0.166, 0.506, 1.132 and 0.148, so the range 0.148–1.132 is correct.
- 1000-image model, half landing: Table 14 gives 0.342, 1.331, 2.184 and 0.154, so the range 0.154–2.184 is correct.
- Every value is below its half-chosen level (2.48, 4.74), so the ordering claim holds.

The threshold-free summary requirement is met only through the quartile Table 15. That table was already in the original, and the main text does not cite it: Table 3 says "Summary of Tables 13 and 14". Seen with R1's eyes, nothing was added, but the written criterion ("is reported") is satisfied.

**R8 (R1, R2).** Table 3 and Table 13 report per-model n (23, 133 and 488) with Wilson intervals. For 23 of 23 the Wilson lower bound is 23/(23 + 1.96²) = 0.857, which matches. The figure is no longer in the abstract or presented as a headline. The gap is the sentence on l. 236: it states n only for the public model and quotes "at least 0.97" with no interval. That minimum is the geometric-mean subgroup value of the 1000-image model (Table 13: 0.970 [0.951, 0.985]), which the main-text Table 3 does not show; Table 3's subgroup row is nominal-only (0.992 minimum). A reader of the main text cannot trace 0.97.

**R9 (R1).** New in this revision: an App. E "Compute" paragraph (absent in the original), with A30 GPU, 10 Mimg at batch 128, about 6.5 min per exact-field run, about 4.3 min per swap sweep, 12–35 min per Jacobian run and 75 CPU-min for the windows. Training time per run is not given, only the image budget. The reproducibility statement still lists only code. Checklist Q5 says the subset weights are not supplied, and per-sample swap outputs are not listed as released. Top-k storage was not added either: "Top-2 and non-pixel versions of =L cannot be computed from the stored outputs" (l. 1204).

**R10 (R1).** "On every model" no longer qualifies the 83% claim anywhere; the remaining hits, l. 1059 and Table 15's caption, are protocol statements. The abstract names the set ("each of the three swapped models (one of them undertrained)") but gives no interval. The conclusion gives both. The criterion asks for both in the abstract and in the conclusion, so this is PARTIAL. The figures match Table 13: 0.830 [0.804, 0.855] public and 0.831 [0.801, 0.858] for the 1000-image model.

**R11 (R2).** The revision has no text on the EDM preconditioning (D = x − σF, so ϱ → 1 as σ → 0 off-atom) and no null-denoiser control. Table 6 still reports raw ϱ medians at σ = 0.585, 0.140 and 0.023 with no control column. The "approach to one" reading (A.6 l. 712, 726; §6 l. 280–281) is unchanged.

**R12 (R3).** The sentence names the exact field and adds "We have not swapped in any other field". Mitigation ideas follow under an explicit hypothesis label: "We state as a hypothesis, not as a result" (l. 313).

**R13 (DA C1).** The revision acknowledges the rival reading in a new §6 paragraph and plans control (ix), but reports no control result. The criterion asks for the control results, so this is NOT_ADDRESSED. The narrowed reading of =L ("lies in the exact field's basin of the image nearest") appears in §5.2 l. 212–213 and §6. However, the title and the §5.2 heading "The image is chosen early" keep the strong framing.

## New issues introduced by the revision (or still present)

| # | Severity | Location | Description | Attribution |
|---|---|---|---|---|
| N1 | minor | App. A.3 "What the statements do and do not say", l. 648–650 | "Section 5.1 measures the relative error on EDM models". In the NeurIPS layout §5.1 is only the model setup, and the relative error moved to App. A.6. The `\ref{sec:edm}` now points to the wrong place. | regression |
| N2 | minor | §6 Scope of the theory / experiments, l. 261–264, 269–271 | Limitations refers to "EXP-1", "the training-law error", "the inpainting experiments one mask and N = 2000" and "five seeds". After the cut, none of these is introduced in the main text: EXP-1 is first defined in App. A.4, l. 661. | regression |
| N3 | minor | §4 l. 163; §5.2 l. 255; §1 l. 43 | Main-text pointers to Figure 5, Table 7 and Proposition B.2/C.x give no "(Appendix …)" marker, although these items now sit in the appendix. A reader of the 9-page text will look for them in the main body. | regression |
| N4 | minor | "Organization of the appendix", l. 506–507 | "Appendix E gives the EDM experiments of Sections 5.1–A.6" is a mixed main/appendix range left over from renumbering. | regression |
| N5 | minor | App. A.2 Hybrid samplers, l. 580–582 | "lands half of them only when the swap comes at s = 0.5 (t = 0.67)" keeps the single-criterion half-landing level as a model property, which the revision removed from the abstract and conclusion (R7). This text was in the original main text and was moved without being updated. | previously_missed |
| N6 | minor | Abstract l. 7–9 | The new sentence "this level is close to where the exact posterior at noised test images concentrates" reads as covering all three swapped models. App. E (l. 1109–1113) says the 1000-image model "lags its posterior … below its range" and the 500-image model's choice level "is not resolved". §2 l. 76 correctly restricts the claim to the public model. | regression |
| N7 | minor | §5.1 l. 185–186 | "the second gives the same conclusions (Appendix E)" sits right before the swap section. The second 500-image model was never swapped (§6 l. 273–275; A.7 (iii)), so the sentence can mislead readers into thinking the swap results replicate. | previously_missed |
| N8 | minor | Checklist Q1, l. 1270–1272 | Claims that the abstract and introduction state the scope "(the three swapped CIFAR-10 EDM models, one latent seed, 500 samples per model)". The abstract and introduction state neither the single latent seed nor 500 samples; only §5.2 and §6 do. | regression |
| N9 | minor | Checklist Q8, l. 1449–1451 vs App. E l. 1068–1069 | Q8 says App. E "gives the training budget", but it gives only the Mimg budget and GPU type, with no training time, so the guideline's per-run compute and total compute are unmet. | regression |
| N10 | minor | Contributions bullet 2, l. 49–51 | Repeats "83% of samples or more on each of the three swapped models" without "(one undertrained)" or an interval, unlike the abstract and conclusion (residual of R10). | regression |
| N11 | minor | §5.2 Reading l. 236 vs Table 3 | "at least 0.97" cannot be traced from main-text Table 3, whose subgroup row is nominal only (minimum 0.992). It comes from the geometric-mean subgroup column of App. Table 13 (R8 residual). | regression |

Numeric cross-check of numbers the revised main text added or kept, against the appendix tables. All consistent except the traceability gap in N11:
- Table 3 matches Table 13 and Table 14: 0.830 [0.804, 0.855], 0.831 [0.801, 0.858], 0.993; subgroup 1.000 [0.857, 1.000], 0.992 [0.959, 0.999], 0.998; n = 23/133/488; ranges 0.148–1.132 and 0.154–2.184.
- l. 242–243 (12%, 77%, 4%; none at s = 2) match Table 16 (0.118, 0.768, 0.044, 0.000).
- The Fig. 1 caption's "at least 93%" matches Table 16 (0.930).
- Table 2's 0.51 [0.47, 0.54], 1.33 [1.29, 1.37], 0.21/0.95 and 0.56/0.82 match Tables 13–14.
- The AUC values 0.988 (σ ≈ 1, l. 58) and 0.990 vs 0.983 (σ = 0.585, l. 254) match Table 7 (rows 1.09 and 0.585).
- The off-atom figure 4.4% for the second model matches Table 12 (44 of 1000).
- Median d1/d2 0.977 and 0.949 match Table 15.
- 379 of 431 = 87.9% is consistent with the 13.8% shared nearest image.

No "??" or undefined references were found in the text.
