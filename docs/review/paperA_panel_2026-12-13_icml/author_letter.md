# Review Letter

## Decision

The decision is Major Revision. The reviewers agree that the core results hold. The proofs the methods reviewer checked close, the recomputed exact-field probabilities reproduce, and the main argument chains are intact. Every reviewer still found something to repair in their area. The most serious concern is significance: the blend results live in a regime that no deployed pipeline uses. Most of the other changes are short corrections to wording, credit and reporting, and the revised manuscript will be reviewed again.

## Strengths

- The paper keeps the exact regression target and trained samplers apart throughout. Claims that could be read as statements about trained networks are fenced off where they are made, and the abstract itself reports that standard velocity networks miss the blends. Every reviewer noted this.
- The new results are original and in scope for ICML. The three-field sign rule, the exact threshold wc = 1/sinh²B and the spectral test draw a crisp new boundary between reweighting and blending. The main text states the difference from the closest prior results and tabulates it.
- The proofs are careful.
  - One two-step template (finite kinetic energy gives convergence; volume expansion gives null off-support basins) is proved once and checked result by result.
  - The non-autonomous invariant-manifold argument is done correctly.
  - The nonhyperbolic threshold case is proved, not left to numerics.
- The numerics are kept apart from the proofs and use proof-derived stopping rules. The reported exact-field probabilities reproduce on independent recomputation.
- The scope is stated honestly and often. The Limitations section names the unclassified cases, and Table 1 places classifier-free guidance as trained in practice in the right regime.
- The privacy reading uses the adjacent field's own metric and states its limits. Copy-detection thresholds are calibrated on non-members, with a sweep and intervals, and the near-duplicate runs show that replication criteria disagree on blends.
- Tables, the glossary and the figures make a large body of results navigable, and the figures carry the main phenomena.

## Required Changes

Significance and scope of the results

1. [§1, p. 2; §9] The blend results (the sign rule, the exact threshold and the spectral test) need strictly positive priors. The manuscript itself says no deployed pipeline produces such priors, and App. A.1 adds that B has no measured value and no direct analogue for class or text conditioning. State this restriction in the Introduction and the Conclusion. Lead the significance case with what is new and usable: the answer to the endpoint-selection question the closest prior work leaves open, and the App. A.1 consequence that reductions in copying under label noise or withheld guidance do not come from the limiting target.
2. [§1, p. 2; Table 1; §9] In the regime where composition is actually deployed, hard conditioning on shared labels, the paper has only the local result of Theorem B.7. There is no global result and nothing for three or more fields. Say so where significance is argued and where Table 1 is discussed.
3. [§6, p. 7; §1, Contribution 4; §7] Learned networks reach the blend basin in more than one seed only with an input centred at a tie known in advance. Present Contribution 4 as a scope result and a limitation rather than as a contribution.
4. [§6, p. 7; App. F.2, p. 78; also §1, §8, §9] No bound links the t → 1 thresholds to the mass at a positive cutoff, and the mass near a tie is not bounded uniformly in h. The partition is therefore a limit at fixed bandwidth, and it separates the two classes only where εB is small. State this in §6 and §8 and wherever §1 and §9 summarise the partition.

Credit to prior work and positioning

5. [§1, Contribution 3, p. 2; §5.1, p. 4; App. C.1] The fixed-strength reweighting result is credited to Jiang & Ma with Liu & Zuazua. However, the App. C.1 deduction covers only coefficients outside (0, 1), and convex two-field mixtures follow only from your Theorem 5.1. Restrict the attribution to the cases the deduction covers, and claim the convex case as new if it is.
6. [§2, p. 3; §5.1] §5.1 sends the reader to §2 for the fixed-strength result, and §2 sends the reader back to §1 and App. C.1. Make §2 state the prior result itself, so the pointer resolves without a loop.
7. [Table 1, conjunction row; Theorem B.5; App. C.1] After the change of variables of App. C.1, the hard conjunction at identifying labels meets the hypotheses of Liu & Zuazua (2026, Theorem 2.5), which already gives convergence to x*_w. Credit them for this qualitative core, and say what Theorem B.5 adds: the proximal characterisation, the quantitative bound, and parts (c) and (d).
8. [Eq. (5), §5.1, p. 5; also the Abstract, §9 and Table 1] Dasgupta et al. (2026, §3.2) derive the label-averaging collapse of eq. (5), but the paper cites them only for their §3.3. Credit them at eq. (5) and in the related Table 1 entries. Note their trained-network observation where you discuss whether trained samplers reach blends.
9. [§2, p. 3; also §1 and App. A.2] Biroli & Mézard (2023) is cited for memorisation by the empirical minimiser, which that paper does not contain. Remove the citation from that claim, or replace it with the intended reference.
10. [App. C.1, p. 34] The paper says Wan et al. (2025) analyse the flow-matching ODE directly. In fact their Proposition 2.2 uses the same change of variables as App. C.1, which C.1 presents without citation. Correct the description and credit them.
11. [§2, p. 3; App. A.2] Wu et al. (2024) is cited for the claim that guidance does not sample the guided target law, which they do not make. Cite Chidambaram et al. (2024) and Bradley & Nakkiran (2025, Theorem 2) instead.
12. [App. A.2, p. 18] The predictor-corrector reading of guidance with exact denoisers holds in Bradley & Nakkiran only for the stochastic variant, in the SDE limit. State that restriction, and say the reading does not carry over to the deterministic flows studied here.
13. [Impact Statement, p. 9; App. A.2] Kim et al. (2026) is presented as a report on trained models. The cited version is a theory of guided reproduction by the exact, Bayes-optimal predictor, which makes it the nearest prior theory for Theorem 5.2(b). Describe it that way, and say how Theorem 5.2(b) goes beyond it.
14. [§2; App. A.2] Four closely related analyses are not discussed:
    - Pierret et al. (2026), on basins of the exact semi-discrete flow-matching field;
    - Jin, Shi & Gu (2026), on classifier-free guidance basins;
    - Ventura et al. (2026), on exact-score guidance and schedules of the kind §8 lists as not covered;
    - Skreta, Akhound-Sadegh et al. (2025), on product-of-experts samplers.

    Discuss each at the statement it bears on, noting any that may postdate the manuscript.
15. [§2, p. 3] The study of Aithal et al. (2024) is empirical, on trained networks, yet §2 groups it with the closed-form routes off the training set; App. A.2 already describes it correctly. Move it out of that group. Conversely, relate the closed-form barycentre endpoints of Scarvelis et al. (2025, Theorem 5.1) to your blends.
16. [App. A.2, p. 17] Vastola (2025) and Bertrand et al. (2025) are placed side by side as if they agree, but Bertrand et al. dispute Vastola's stochasticity mechanism. State that the two works disagree, and on what.
17. [App. A.2, p. 18] Chen et al.'s (2024) anti-memorisation guidance is switched on by a state-dependent indicator, with similarity-dependent scales. Theorem 5.2 covers only constant or time-only coefficients, yet the text right after Chen et al. implies their method falls under it. Add the same caveat the paragraph already gives for dynamic negative guidance.
18. [App. A.3, p. 21] Example A.1 credits Remark 2.7 of Liu & Zuazua (2026), which gives only the one-dimensional midpoint case. The full planar example is in Liu & Zuazua (2025, Remark 3.6 and Figure 3). Credit each paper for what it states.
19. [Table 8, App. C.1, p. 36] The −1/2 guidance bound is in Remark 4 of Azangulov et al. (2026), not in their Theorem 3, as App. A.2 already says. Relabel the Table 8 row.

Statements that drop a hypothesis or are wrong as worded

20. [App. C.6, Remark C.6(iii), p. 53] The remark says that the basin interval and the probability of reaching z depend on the pair separation r. A change of variables shows they do not; Reviewer 1 also confirmed this numerically. Replace the clause with the r-invariance statement and its short proof. Theorem 5.3, Table 17 and Figure 2(b) then hold for any two atoms.
21. [App. C.9, Corollary C.15(c), p. 68] The direction that gives probability 0 at or below wc holds only for absolutely continuous sources. A source with an atom at the origin is a counterexample, by your own Theorem 5.3(b). Add the absolute-continuity hypothesis.
22. [§5.1, proof idea after Theorem 5.1, p. 5; Table 5; App. C.4] The sketch says the time dependence of F only lowers the energy, but the explicit time derivative has a nonnegative term. The appendix proof is correct only because it adds the ½εR² term. The sketch also says Θ stays away from zero near off-support limits, which fails near the midpoint in Example A.1. State the energy with the ½εR² term, and say that Θ is bounded below only at the good times, in all three places.
23. [App. A.3, p. 20] The gloss on (S2) offers a sufficient condition that fails when Θ can be negative, and Reviewer 1 gives a closed-form counterexample. Restrict the gloss to nonnegative Θ, or state the condition the proofs actually use.
24. [§5.4, p. 6] The sentence after Theorem 5.4 implies that wc is the exact threshold for a blend in symmetric configurations such as the regular simplex. Exactness is proved only for two-atom ties. Say that wc is exactly where the equilibrium becomes a sink and is sufficient for a blend, or supply the argument for the regular simplex.
25. [§1, p. 3; Table 1] The summary sentence on conjunctions and the Table 1 conjunction cell drop the hypothesis of half log-odds ±B at a tie. Your own App. A.3 example (odds 3 and 4/5) favours different examples, yet its midpoint repels for every w ≥ 0. Add the hypothesis in both places.
26. [Impact Statement, p. 9; App. C.5; Table 1; App. A.3] Theorem 5.2(b) is proved for w ≥ 0. The Impact Statement and App. A.3 drop that condition, and with w = −3/4 under an identifying hard label the flow blends. The hard-label schedule result also exists only as an unnumbered paragraph closing the C.5 proof, while Table 1 credits it to Theorem 5.2. Give that result a numbered statement, cite it in Table 1 and App. A.3, and add w ≥ 0 wherever it is dropped.
27. [Table 6, last row, p. 23] At a simplex edge midpoint the effective strength is negative for small w, which Theorem C.14 does not cover. The claim of probability 0 still holds there through Proposition 5.5(a). Cite that result for the negative range, or extend the C.9 setting.
28. [App. A.3, remark after Example A.1, p. 21] The exceptional hyperplane passes through the midpoint exactly when the two atoms have equal norm, but the remark says it does not pass through the midpoint. Add the equal-norm exception.
29. [§6, p. 7] At a two-atom tie, the order ε^−2 belongs to the data predictor. The velocity's spatial derivative is of order ε^−3, yet §6 attributes ε^−2 to the exact field. State the two orders separately.
30. [Table 3, p. 14] The glossary says a blend arises only under a signed combination of fields. Yet under hard conditioning an unsigned two-field average already blends (eq. (5), Table 1), and class-label averaging charges a two-class tie (Theorem B.7(c)). Restrict that qualifier to positive priors.

Numerical reporting

31. [App. F.2, guided label averaging paragraph, p. 75] For the combination of all three perturbations, the text gives neither the pairing of weights with B nor the sign of B_u, and the result depends on both. Under the convention of Theorem 5.3(c), Reviewer 1's recomputation does not reproduce the stated range of 0.71 to 0.86. Theorem 5.3(c) is a local existence statement and predicts no range. State the configuration, its value and range, and how the bisection was seeded for asymmetric fields. Describe the result as consistent with Theorem 5.3(c), not predicted by it.
32. [App. F.2, p. 75; Table 17] Figure 2(b) plots near-threshold points that support the linear onset, but Table 17 lists only a few ratios. Tabulate the plotted values, or reword the F.2 sentence that says Table 17 lists them.
33. [App. F.2, signed combinations paragraph] Report the protocol behind the count of 143 of 3841 random signed combinations, in two or three sentences:
    - how the combinations were sampled;
    - the rule that detected a profile;
    - how many subtract an intermediate prior without having a sink.
34. [Table 16 caption, App. F.2, p. 80] The caption's edge-midpoint masses (0.42 and 0.29) trace to none of the reported estimates. F.2 gives 0.409 and 0.294; Table 2 and the Table 18 caption give 0.426 and 0.306. Print one reported estimate with its sample size.

Presentation and the balance of main text and appendix

35. [§5.1, p. 5; also §4, §5, §7 and App. A.3] Fact 4.1 and Theorem 4.2 carry main-text numbers but are stated only in App. A.3. The formal statements behind negative prompts, the critical case w = wc and hard conditioning are only in the appendix, and Proposition 5.5 has no proof idea. Make these changes:
    - State Corollary C.15 and Proposition C.8 in the main text.
    - Add a short proof idea for Proposition 5.5.
    - State or renumber Fact 4.1 and Theorem 4.2.
    - Recover the space from §§5.1–5.2 and from the numerical detail of §7.
36. [Abstract, p. 1] The abstract has eight sentences and about 270 words, and it uses profiles, face conditions and log-odds ±2B before defining them. Shorten it to ICML's guidance, keeping:
    - the question and the reweighting result;
    - the sign rule with its threshold;
    - the contrast with hard conditioning;
    - the caveat about learned networks.

    Move the spectral criterion and negative prompts to the Introduction.
37. [Table 2; also Table 3 and §5.5] B and wc change meaning between configurations, including between rows of Table 2. Use a distinct symbol for the vertex log-weight, and give the triangle's wc in the Table 2 caption, so the table reads without App. A.
38. [Reproducibility statement, p. 16; also App. F.2 and App. C.9] The floating-point checks of App. F.2 rest on Propositions F.4 and F.10–F.12, which appear only in an extended version in the supplementary material. Artefact paths also appear inside proof sections. Fold the needed statements into the appendix, and keep artefact paths in the reproducibility statement.

Privacy, replication and claims about trained text-to-image models

39. [App. A.1, p. 16; also the Impact Statement] Every theorem concerns the velocity field of the linear interpolant. App. A.1 and the Impact Statement nevertheless draw conclusions about text-to-image studies that use variance-preserving latent diffusion. State the bridge from your field to those models and samplers, and say which samplers those studies used; otherwise narrow the claim to the case where the bridge holds.
40. [§7, p. 8] §7 reports results under a nearest-to-second-nearest ratio test and under SSCD copy detection. Cite Yoon et al. (2023) and Pizzi et al. (2022) where the numbers appear, and spell out SSCD at first use.
41. [App. A.1, p. 17; also the Impact Statement] The only formal privacy reading is a membership test by an adversary who already holds the record. The cited extraction work, Carlini et al. (2023, §5.3), assumes an adversary who holds the labels but not the images, which your CIFAR-10 design instantiates. Make these changes:
    - Add this label-holding adversary to App. A.1 and the Impact Statement.
    - Report its one-query success probability at the 48 training conditions.
    - Cite Carlini et al. (2023, §5.3).
    - Replace the statement that only the data holder has the labels with a statement of when labels are public.
42. [App. A.1, p. 17] Exposure is summarised at a single query and averaged over 48 conditions, which hides the most exposed records. Make these changes:
    - Report the distribution (minimum, median, maximum) of the self-weight and of the largest weight over the conditions.
    - State the query-budget form of exposure and its limit under an adversary-chosen query.
    - Add the one-line differential-privacy lower bound on δ that the membership reading implies.
43. [App. A.1, p. 17; also the Impact Statement] App. A.1 treats a blend as leaking only to an adversary who holds one endpoint. When the charged midpoints contain an odd cycle, the atoms can be recovered from the blends alone. Add this inversion to App. A.1, and state in the Impact Statement what harm blends add relative to verbatim outputs.
44. [§7, p. 8; also App. F.1 and App. A.1] The replication and leakage terms shift meaning between passages. Make these changes:
    - Add a short table that maps each criterion, including exposure, to its definition and to the passages that use it.
    - Rename the trained-sample category that §7 calls off-support.
    - Qualify the copy share wherever it is thresholded.
    - Report the Carlini et al. (2023, §5.1) criterion for the CIFAR-10 samples.
45. [§7, p. 8] The contrast between the off-support samples and the held-out images is a floor effect. App. F.1 shows the order reverses without the cosine floor, and the rates are similar among images that clear it. Drop the contrast, or report it with the conditional rates.
46. [Impact Statement, p. 9] The first sentence names conditional flow-matching samplers in general, and the restriction to the exact field arrives only in the second sentence. Make the exact field the subject of the opening sentence.

## Suggested Changes

47. [§2, p. 3; reference list] §2 does not say what each closest result proves and leaves open: two laws only, with the question of which equilibria are reached still open. The pinned preprint versions also keep changing. Add two sentences that say this, and re-check the cited theorem numbers against the current versions.
48. [Abstract; §1, Contributions; §9] The restriction to the deterministic flow appears only in §8 and the Impact Statement. State it also in the Abstract, the Contributions and the Conclusion.

## Questions for the Authors

- Reviewer 3 asks about the coverage claim for the latent-diffusion studies. Beyond the change of variables in App. C.1, does it assume deterministic autoencoder latents? If fine-tuning samples the encoder posterior, the target falls in an anisotropic form of the endpoint-noise class (last row of Table 1), for which the guidance results are not stated.
- Reviewer 3 also asks about the hull column of Table 9, which puts a share of the off-support samples close to the hull of their nearest training images. Are these samples near sparse convex combinations of a few training images, which would bear on multi-record composites, or near dense averages, which would point to blur?
- The Devil's Advocate asks you to reconsider the Impact Statement's inference from the fixed-step RK4 positive control. App. F.2 reports that the logit-coded runs agreed with the blend only through rounding, and that translated runs put every source at the origin. On that reading, the control shows only that fixed-step RK4 does not resolve an attracting tie, and says nothing yet about whether fixed-step sampling helps or harms a deployed sampler. Would you reword the sentence accordingly?

## Appendix

### How This Review Was Run

This review was simulated by AI. Five reviewer roles ran:
- a Journal-Fit Reviewer, acting as a senior area chair for ICML 2027;
- Reviewer 1, on methods and proofs;
- Reviewer 2, on the field and prior work;
- Reviewer 3, on privacy, security and replication;
- a Devil's Advocate.

Each role first committed its scoring plan without seeing the manuscript, then reviewed the full manuscript in a separate session. An editorial synthesis then combined the five reports, and the decision follows the review contract mechanically from the reviewers' dimension scores.

All five roles ran on the same AI model family, so their errors may be correlated. The roles did not receive one another's reports. They could, however, reach a shared folder through file tools; a transcript check found that none opened another role's report.

Two reviewers had extra help:
- Reviewer 1 received proof-audit notes from ten helper agents, each checked by a second agent that tried to refute it.
- Reviewer 2 received notes from six helper agents that compared the manuscript's citations with the cited papers.

This letter is for reading. A re-review or the revision coach takes the decision package, not this letter.

### Limits of This Review

- The review is AI-simulated, and it is not calibrated against human reviewers.
- The supplementary material was not reviewed. This includes the code and the extended version that holds Propositions F.4 and F.10–F.12.
- When the panel was set up, the proofs in Appendices B to E were read at the level of their statements, Figure 9 was read only through its caption, and App. F.2 was read only in part. In the review itself every reviewer received the full text. Reviewer 1 checked the proofs with the helper agents, and Reviewer 3 viewed the pages that hold Figure 9.
- The reviewers worked from a text extraction of the 87-page PDF and from rendered pages; some figure graphics were read only through their labels and captions.
- No target-venue criteria were bound to this review, so it makes no claim of alignment with ICML's own reviewing criteria beyond what the reviewers state.
- The quotation check of this letter ran against the text extraction of the manuscript.

### Reviewer Summaries

- Journal-Fit Reviewer: the new results are original and in scope for ICML. Their significance for its readers is thin, because they live in a regime with no deployed counterpart, and the 8-page main text leaves several advertised claims to the appendix.
- Reviewer 1 (methods and proofs): every load-bearing proof checks line by line, and the recomputed exact-field probabilities reproduce. Fourteen minor defects sit in a corollary, remarks, proof sketches, summary sentences and numerical reporting. This reviewer's own view was that minor revision would suffice.
- Reviewer 2 (field and prior work): the domain core is stated correctly. Seventeen minor errors sit in the layer that describes and credits prior work: credit that is missing or misplaced, works cited for claims they do not make, recent analyses not discussed, and an unstated transfer to text-to-image studies.
- Reviewer 3 (privacy, security and replication): the privacy reading is carefully confined to the exact target. Six minor gaps leave connections to extraction, membership inference, differential privacy and copy detection unmade, or use replication terms loosely.
- Devil's Advocate: no critical challenge. Every headline argument chain was rebuilt and found intact. Its one major point is that the partition is proved for t → 1 at fixed bandwidth and is not uniform in h at a fixed cutoff, which is reflected in change 1 and change 4.

### Advisory Checks

These checks do not change the decision, and nothing in the body of this letter comes from them.
- Suggested-reference check: 38 of the 41 works the reviewers named were found in a bibliographic index. The three not found are Jiang & Ma (2026), whose arXiv identifier and title had no match, and two listings of Yoon et al. (2023), which carry no identifier.
- Reviewer claim check: a separate judge read 47 reviewer findings against the manuscript text. It found 32 consistent with the text and 11 not checkable from the manuscript alone. It marked 4 as contradicted by a passage it quoted; these bear on changes 15, 18, 39 and 40. Read the quoted passages in the decision package before acting on those changes.
- Retraction check: not run, because it is opt-in and was not requested.
- Acronym check: run on the text extraction of the manuscript. It lists acronyms used without a definition in the extracted text, for example MLP, PN, PL, SSCD, RK4, ODE and CFM, and repeated venue abbreviations in the reference list.

### Item Map

| Item | Record ref |
|------|------------|
| 1 | R1 |
| 2 | R2 |
| 3 | R3 |
| 4 | R4 |
| 5 | R5 |
| 6 | R6 |
| 7 | R25 |
| 8 | R26 |
| 9 | R27 |
| 10 | R28 |
| 11 | R29 |
| 12 | R30 |
| 13 | R31 |
| 14 | R32 |
| 15 | R34 |
| 16 | R36 |
| 17 | R38 |
| 18 | R39 |
| 19 | R40 |
| 20 | R11 |
| 21 | R12 |
| 22 | R13 |
| 23 | R14 |
| 24 | R15 |
| 25 | R16 |
| 26 | R17 |
| 27 | R22 |
| 28 | R23 |
| 29 | R24 |
| 30 | R35 |
| 31 | R18 |
| 32 | R19 |
| 33 | R20 |
| 34 | R21 |
| 35 | R7 |
| 36 | R8 |
| 37 | R9 |
| 38 | R10 |
| 39 | R33 |
| 40 | R37 |
| 41 | R41 |
| 42 | R42 |
| 43 | R43 |
| 44 | R44 |
| 45 | R45 |
| 46 | R46 |
| 47 | S1 |
| 48 | S2 |
