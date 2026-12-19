# Advisory check of the seat findings (2026-12-18 panel)

Each finding in a seat's Phase 2 report was given to a separate agent that tried to refute it (batches of at most six). A critical finding also got a second check on the merits alone. The checkers read the manuscript text, the PDF and `paper_theory/main_conf.tex`, and that seat's own report; no other seat's files, no helper notes.

**This file is advisory.** No call that wrote the decision, the roadmap or the letter saw it. A verdict here is one more model's reading, not a ruling: the author decides.

## Summary

| Seat | Findings | confirmed | partly_confirmed | refuted | cannot_determine | no verdict |
|---|---|---|---|---|---|---|
| Journal-Fit Reviewer (EIC) | 7 | 3 | 4 | 0 | 0 | 0 |
| Reviewer 1 (methodology) | 16 | 13 | 2 | 1 | 0 | 0 |
| Reviewer 2 (domain) | 12 | 8 | 4 | 0 | 0 | 0 |
| Reviewer 3 (perspective) | 8 | 4 | 4 | 0 | 0 | 0 |
| Devil's Advocate | 5 | 3 | 2 | 0 | 0 | 0 |

## Journal-Fit Reviewer (EIC)

### W1 (major) — §1 p. 1 (regime paragraph); §1 p. 2 ('What the answer changes'); §9 Conclusion p. 8; Table 1 p. 3

**Finding.** The headline new results need every combined field to have a strictly positive prior on a common finite support. These are the sign rule (Prop. 5.5), the exact threshold wc = 1/sinh²B (Thm 5.3, Cor. 5.6) and the spectral test (Thm 5.4). In practice that means Gaussian label noise on labels that identify each example, then averaged, guided or composed across records. The authors say no deployed pipeline does this, and that the log-odds setting the thresholds have no measured deployed value. Composition is actually deployed under hard conditioning on shared labels. There the paper has only a local appendix result (Thm B.7) and nothing for three or more fields. ICML readers therefore get an exact answer about a configuration no one is known to run. The practical consequences claimed in 'What the answer changes' stay hypothetical.

**Seat's quote.** "we know of no deployed pipeline that then averages, guides or composes such labels across records"

**Seat's proposed fix.** Minimum: move the best evidence that h > 0 priors occur into §1. That evidence is the Gaussian text-embedding-noise arm of Somepalli et al. (2023a) and the latent-diffusion change of variables, now in App. A.1 and the Impact Statement. Say which results it supports (reweighting) and which it does not (blends). Then either describe a concrete setting where noised per-record conditioning is composed, or reframe the blend results as a property of the regression target, and say so in the abstract. Stronger: move the shared-label hard-conditioning analysis (Thm B.7) into the main text and extend it to a global or three-field statement.

**Check (textual and merits): partly_confirmed**, severity overstated, confidence medium.

- Textual: The quotes are exact. On p. 1 (§1) the paper says: "we know of no deployed pipeline that then averages, guides or composes such labels across records, so the log-odds that set our thresholds have no measured deployed value. The blend results below, the sign rule, the threshold and the spectral test, hold only in this regime". On p. 2: "with shared labels, where composition is deployed, the conjunction charges a tie for every w ≥ 0 (Section 5.5), a local result: there we have no global result and none for three or more fields." The Conclusion on p. 8: "These blend results need strictly positive priors, which no known deployed pipeline produces." Somepalli et al. (2023a) and the latent-diffusion change of variables appear only in App. A.1 (pp. 16-17: "their arm that adds Gaussian noise to the text embedding during training is label noise and gives positive priors") and in the Impact Statement (p. 9), never in §1. Two parts of the finding are already handled in the main text. (i) The requested reframing as a property of the regression target is in place. Abstract, sentence 1: "the regression target that a network is fitted to". §1, p. 1: "We ask a question about the regression target, not about a trained model ... it does not say what a trained sampler produces". (ii) The content of Thm B.7(c) is not appendix-only. §5.5, p. 6: "if a and b lie in two disjoint classes and nn(z) = {a, b} ... the two-class conjunction gives Pr(X1 = z) > 0 for every w ≥ 0 under a Gaussian source (Theorem B.7(c)), a local result". It also appears in §1 (p. 2), in Table 1 (p. 3) and in the Conclusion.
- Substantive: The restriction is real. Thm 5.3, Cor 5.6, Thm 5.4 and Prop 5.5 are proved only for priors in P+_N, and the paper concedes that it knows of no deployed cross-record composition. The finding overstates in three ways.
(1) "An exact answer about a configuration no one is known to run" leaves out Thm B.7(c). That theorem proves that the deployed hard shared-label conjunction gives a midpoint positive probability at every w ≥ 0. It is 'local' only in that it does not classify the other endpoints. B.7 also covers K conditions, so "nothing for three or more fields" holds only for general signed combinations, the '–' row of Table 1.
(2) 'What the answer changes' is not wholly hypothetical. Its reweighting and copy-share part applies to a published h > 0 pipeline: through the change of variables in App. C.1, it covers the embedding-noise arm of Somepalli 2023a (App. A.1). Only the blend thresholds under positive priors lack a deployed instance.
(3) Positive priors arise from Gaussian noise on any conditioning embedding, not only on identifying labels. App. A.1 says so for captions.
What remains is an editorial judgement on significance that the paper has already conceded, plus one placement issue.
- Smallest fix if it stands: In §1, after the noise-augmentation sentence, add one clause. It should name the Gaussian text-embedding-noise arm of Somepalli et al. (2023a) as a published h > 0 instance, covered by Thms 5.1-5.2 (reweighting). It should add that the blend results also need composition across records, for which no deployed instance is known.

### W2 (major) — §7 p. 8; Table 2 p. 8; §6 and Prop. D.1 (p. 7); §8 p. 8

**Finding.** The evidence that trained samplers follow the exact field is narrow and mostly negative. Standard velocity MLPs miss the blend at every guidance strength. Data predictors reproduce a blend in more than one seed only with an oracle input asinh(tx/ε²) centred at a tie known in advance, and not in every seed even then. The blend runs use two MLP types in d ≤ 2 with three to five seeds. The CIFAR-10 label-noise networks do not follow the label-noise reference, and text-conditioned samplers are untested. Prop. D.1 makes regular learned fields atomless, so the atom-versus-blend dichotomy does not survive regular approximation. The paper is candid about all of this. Still, its practical consequences (composition thresholds, where copy-share reductions come from) assume the exact field is informative about trained samplers near ties, and that is shown only under oracle conditions.

**Seat's quote.** "Learned guided label averages reproduce a blend in more than one seed only with the input asinh(tx/ε2 ) centred at the tie, and even then not in every seed."

**Seat's proposed fix.** Minimum: state in §1 and §6 what the exact-field results predict for a regular learned field at a finite cutoff, for example the mass within δ of a blend that Table 2 measures. Limit the practical claims to that. Stronger: a compositional experiment with a conditioned image or text model trained to memorise a small dataset, measuring mass near midpoints of tied pairs below and above wc. Or a bound on near-blend mass for learned fields whose Lipschitz constant scales as ε⁻², the scaling §6 identifies.

**Check (textual and merits): partly_confirmed**, severity overstated, confidence medium.

- Textual: The paper itself states every fact listed.
- Table 2 caption, p. 8 (the quote is exact).
- §7, p. 8: "Our standard velocity MLPs miss the blend at every guidance strength" and "Networks trained with label noise match the second moment of the label-noise reference in d = 2, not on CIFAR-10".
- §8, p. 8: "Blend runs use two MLP types in d ≤ 2 with three to five seeds ...; text-conditioned samplers are untested".
- §6, p. 7: "the atom-versus-blend dichotomy of Section 5 does not survive regular approximation".
The paper also disclaims transfer explicitly:
- the abstract's last sentence;
- §1, p. 1: "it does not say what a trained sampler produces. Little of it transfers, which we report as a scope result and a limitation";
- the Impact Statement, p. 9: "Under the exact field and as t → 1, the composition thresholds indicate ... This risk is not shown for deployed samplers".
§6 already names the finite-cutoff observable that the fix asks for: "it can put almost all its mass within any distance δ of the atoms, which replication criteria measure, as Table 2 does". §8 says "we give no bound for learned fields".
- Substantive: The description of the evidence is correct: two MLP types, d ≤ 2, at most five seeds, mostly negative. The finding then says the practical consequences "assume the exact field is informative about trained samplers near ties". That is wrong for one of its two examples. The copy-share sentence (p. 2: a reduction in a trained sampler "comes from the fit, the finite cutoff or the discretisation") argues by elimination from the target. It holds whether or not networks follow the target. The composition thresholds are stated only for the exact flow as t → 1.
Prop. D.1 also cuts both ways. Part (a) makes velocity fields with integrable Lipschitz bounds atomless. Part (b), with the example in App. D (p. 70), shows that a 1-D data predictor (x̂1 − x)/ε keeps attracting fixed points, and that a predictor with bounded derivative can reproduce w_c.
What remains is the significance concern already counted in W1. No stated claim goes beyond the evidence.
- Smallest fix if it stands: Optional: add one sentence in §6. It should say that for a regular learned field the exact-field results predict only near-blend mass at a finite cutoff, for which no bound is given (§8), and that the thresholds are statements about the regression target.

### W3 (minor) — Main text pp. 1–8, esp. §1 'What the answer changes' (p. 2), §5.1 (p. 4), Table 1 (p. 3), §7 (p. 8)

**Finding.** The 8-page body leans on the appendix enough to break the reading. A script count finds about sixty appendix pointers in eight pages: 27 section pointers, 22 appendix-numbered results, 11 appendix tables and one appendix figure. Thms 5.1 and 5.2 appear only as conclusions, with the full statements in App. A.3. Table 1 cites Thm 5.2(b′), which only the appendix states. The operative hard-conditioning results, Thms B.5 and B.7, are appendix-only, though they cover the regime closest to practice. §7 summarises its evidence mostly through pointers to appendix tables. The central chain from Thm 5.3 to Cor. 5.6 can be read on its own, so this is a clarity problem, not missing results.

**Seat's quote.** "Theorems 5.1 and 5.2 are stated in full in Appendix A.3 with their numbers; we state their conclusions."

**Seat's proposed fix.** State Thms B.5 and B.7(c) informally in §5.5. Keep the key numbers in §7 rather than only table pointers. Cut to at most one appendix pointer per paragraph where the reader need not follow it. Fold the detail of 'What the answer changes' into Table 1 or a short list.

**Check (textual and merits): partly_confirmed**, severity fair, confidence high.

- Textual: The pointer density is confirmed. My own regex count over pp. 1-8 gives 64 pointers, against the seat's 61:
- 28 appendix-section pointers, 8 of which are '[Proof: Appendix C.x]' or 'Proof idea (Appendix C.x)' tags;
- 23 appendix-numbered results;
- 12 appendix tables;
- 1 appendix figure.
On p. 4: "Theorems 5.1 and 5.2 are stated in full in Appendix A.3 with their numbers; we state their conclusions." Table 1 (p. 3) cites "Thm. 5.2(b, b′)", and (b′), the growing-schedule case, is stated only in App. A.3 (p. 22). Confirmed.
Two sub-claims are already handled. Thms B.5 and B.7(c) are already stated informally in the body.
- §5.1, p. 5: "with identifying labels the hard conjunction sends every source to one point, at a two-atom tie the midpoint, for every w ≥ 0 (Theorem B.5)".
- §5.5, p. 6: the two-class conjunction gives Pr(X1 = z) > 0 for every w ≥ 0 (Thm B.7(c)).
§7 (p. 8) also gives its key numbers inline: 143 of 3841, 0.048, within 0.029, 0.055 over, 0.168 and 0.276. Table 2 is in the main text.
- Substantive: In the body, Thms 5.1 and 5.2 already give the setting and the conclusion of parts (a)-(c). "Only conclusions" is the paper's own modest wording rather than a real gap. The one material dependency on the appendix is (b′): Table 1 uses it for the schedule part of the hard-identifying guidance cell. The proposed fix for B.5 and B.7(c) is already in the paper, and "§7 mostly through pointers" is overstated. The density is real, but about 8 of the pointers are standard proof-location tags. As the seat says, this is a clarity problem, not missing results.
- Smallest fix if it stands: Either add (b′) to the main-text Thm 5.2 (one line) or cite only 5.2(b) in Table 1. Merge the duplicated '[Proof: Appendix C.x]' and 'Proof idea (Appendix C.x)' pointers.

### W4 (minor) — Prop. 5.7 (p. 7) vs Appendix C.8 (p. 65); Table 4 (p. 15); Table 6 (p. 24); appendix overview (p. 14)

**Finding.** Prop. 5.7 sends the reader to Appendix C.8 for its proof. There the result is titled Proposition C.8, and Tables 4 and 6 and the numerical appendix cite 'Prop. C.8'. This contradicts the appendix overview's promise that each main-text result is restated with its original number. A reader looking for Prop. 5.7 does not find it under that number.

**Seat's quote.** "Proposition C.8 (Negative prompts blend on one bounded interval of scales)"

**Seat's proposed fix.** Restate the result as Proposition 5.7 in Appendix C.8, and update Tables 4 and 6 and the later citations. If C.8 is meant as a different, fuller statement, say how it relates to Prop. 5.7.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: p. 7: "Proposition 5.7 (Negative prompts blend on one bounded interval of scales) ... [Proof: Appendix C.8]". p. 65 (App. C.8): "Proposition C.8 (Negative prompts blend on one bounded interval of scales)", stated with explicit g_s, Q_s and I_s = (g_s(x2), g_s(x1)). The overview on p. 14 says: "Each main-text result is restated, with its original number, before the proof of its first part". The other numbered results are restated under their numbers: Thms 5.1 and 5.2 (p. 21), 5.3 (p. 50), 5.4 (p. 56), Prop 5.5 (p. 64), Cor 5.6 (p. 69). Prop 5.7 is not. Table 4 (p. 15) has a 'Prop. C.8 (negative prompts)' row and no 5.7 row. Table 6 (p. 24) cites "(Prop. C.8)", and App. F (pp. 79-80) cites "Proposition C.8". No sentence relates C.8 to 5.7.
- Substantive: C.8 is a fuller statement and implies 5.7. Part (b) gives I_s and the positive probability. Parts (a) and (b) give probability 0 elsewhere, except at no more than two degenerate values. So the proof is present and only the numbering is broken. The source has two separate labels, prop:negprompt-int in the body and prop:negprompt in C.8. The non-conference branch also has a linking sentence, '(Proposition ... gives its ends)', which the ICML build drops.
- Smallest fix if it stands: In App. C.8, add one sentence: "Proposition C.8 refines Proposition 5.7, which follows from its parts (a)-(b)". Alternatively, restate the result as Proposition 5.7. Add a Prop. 5.7 row to Table 4.

### W5 (minor) — Figure 1 panel (c) and caption (p. 2); Contribution 2 (p. 2); end of §1 (p. 3); Thm 5.4(d) (p. 6)

**Finding.** Notation is used before it is defined. Figure 1 uses v̄ in panel (c) and its caption, and the main text never defines it: Thm 5.4(d) speaks of 'the guided label average' and M_av. The caption also gives one w for panels (b) and (c) as a multiple of a threshold that belongs only to panel (c)'s field. Contribution 2 uses 'nondegenerate profile' and 'the central profile ξ = 0' four pages before profiles and ξ are defined in §5.4. The introduction relies on 'a face condition' before Thm 5.4(c) states it. The main text also overloads D (training set; Cu − Cav), F (profile function; faces) and C (candidate set; Cav, Cu).

**Seat's quote.** "w = 2.32 = 2wc for the guided average v̄ (Theorem 5.4(d))"

**Seat's proposed fix.** Define v̄ in the Figure 1 caption and say that wc is the threshold of the field in panel (c). Phrase Contribution 2 and the end of §1 without ξ and faces, or define them on first use. Rename the overloaded symbols.

**Check (textual and merits): partly_confirmed**, severity fair, confidence high.

- Textual: Confirmed:
- v̄ appears only in Figure 1, in the title of panel (c) ("(1 + w) v̄ − w v*_unc, same w") and in the caption on p. 2. A text search finds no definition anywhere. The longer caption in the source that defines v̄ sits in the non-conference branch. The v1 of panel (a) is also undefined.
- Contribution 2 (p. 2) uses "nondegenerate profile" and "the central profile ξ = 0", which are defined on p. 6 (§5.4).
- p. 3 says "if every profile is nondegenerate and a face condition holds" before Thm 5.4(c) states the condition on p. 6.
Partly handled or refuted:
- The caption already ties w_c to panel (c): "2wc for the guided average v̄".
- In the PDF the training set is calligraphic 𝒟 (p. 3) and the candidate set is calligraphic 𝒞 ⊆ 𝒞′ (eq. 4, p. 4). These are distinct glyphs from italic D = C_u − C_av and from C_av, C_u (Thm 5.4(d), p. 6). The D and C overloads are artefacts of the text layer.
- The real overloads in the PDF are italic D, used for the derivative D_L in (9) and for the matrix D in (10), and italic F, used for the profile function in (8)/(13) and for the face F in Thm 5.4(c).
- Substantive: The undefined v̄ (and v1) and the use of profile, ξ and face before their definitions are real readability defects. The complaint about the caption's threshold, and the D and C overload claims, are largely refuted. The seat missed the D_L versus D overload inside §5.4.
- Smallest fix if it stands: In the caption, define v̄ as the average of the three conditional fields (log-weight κ = 2 on each vertex), with w_c = 1.160 from Thm 5.4(d), and define v1. Reword Contribution 2 and p. 3 without ξ, 'nondegenerate profile' and 'face condition', or add a forward pointer to §5.4. Rename the matrix D in (10) and the face F.

### W6 (minor) — Thm 5.2(b) in §5.2 (p. 5); Table 1 hard-identifying column (p. 3); Appendix C.1 (p. 37); Table 8 (appendix)

**Finding.** Thm 5.2(b) covers hard conditioning at an identifying label with fixed w ≥ 0, where every trajectory goes to the labelled atom. The main text states it and Table 1 credits it to 'Thm. 5.2(b, b′)'. Only App. C.1 says that, for fixed w > 0, the convergence also follows from Liu & Zuazua (2026), Theorem 2.5 and Corollary 3.7. The detailed comparison with prior endpoint claims (Table 8) is also appendix-only. Part (b) is not claimed as new in the contribution list, so this is a matter of placement, not misattribution. But a reader of the main text cannot see the overlap.

**Seat's quote.** "the convergence of every trajectory to the labelled atom in Theorem 5.2(b) also follows from their Theorem 2.5 and Corollary 3.7"

**Seat's proposed fix.** Add one clause after Thm 5.2(b) in §5.2 and a 'cf. Liu & Zuazua (2026)' in the Table 1 cell. Consider a three-row version of Table 8 in §2.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: §5.2 (p. 5) states Thm 5.2(b) with no credit: "(b) Under hard conditioning at an identifying label y^i, guidance with a fixed w ≥ 0 sends every initial point to a_i." In Table 1 (p. 3), the hard-identifying guidance cell reads "the identified atom (Thm. 5.2(b, b′))", while the adjacent shared-label cell credits "(Liu & Zuazua, 2026)". App. C.1 (p. 37): "the convergence of every trajectory to the labelled atom in Theorem 5.2(b) also follows from their Theorem 2.5 and Corollary 3.7". The words "only App. C.1" are slightly inaccurate: App. A.3 (p. 22) also says "for a fixed w > 0, Liu & Zuazua (2026, Theorem 2.5(ii) and Corollary 3.7) give the rate O(ε)". That is still appendix. Table 8 appears only on p. 37. §2 (p. 3) says Liu & Zuazua prove convergence for two finite atomic laws "and leave open which limits are reached (their Section 7)".
- Substantive: Checked against arXiv:2605.12231v2.
- Thm 2.5(i): for finite atomic laws and every λ ≥ 0, every trajectory converges to a point of E_λ.
- Cor. 3.7: if A1 ⊆ A2 and λ > 1, the endpoints lie in A1 ∪ S1 for every deterministic initialization.
Take A1 = {a_i}, so S1 = ∅, and λ = 1 + w > 1. Through the change of variables in App. C.1, every trajectory then ends at a_i. The case w = 0 is Fact A.1(b). So the overlap is real. §2's "leave open which limits are reached" is true in general but not for this nested one-atom case. This is not misattribution: 5.2(b) is not claimed as new, and (b′) and the explicit bound go beyond Liu & Zuazua.
- Smallest fix if it stands: After Thm 5.2(b), add: "for fixed w > 0 this also follows from Liu & Zuazua (2026, Thm 2.5 and Cor. 3.7; App. C.1)". Add "cf. Liu & Zuazua, 2026" to the hard-identifying guidance cell of Table 1.

### W7 (minor) — Impact Statement (p. 9); App. A.1 (pp. 16–17)

**Finding.** The Impact Statement takes about 1.25 columns and carries technical argument absent from the 8-page body. It contains the latent-diffusion change of variables and the claim that the result covers Somepalli et al.'s Gaussian text-embedding-noise arm. It also gives one-query exposure probabilities for the Carlini et al. adversary (median 0.93 at h = 4, 0.15 at h = 6), the odd-cycle reconstruction by blends, and the fixed-step RK4 positive control. These are backed in App. A.1, but several are the paper's best argument for practical relevance (W1). The ICML 2027 call places no limit on the statement's content, so this is not an admissibility issue. Still, body-only readers miss the argument, and the statement reads as overflow.

**Seat's quote.** "For latent diffusion this holds through a change of variables, for the latent codes of the training images and for deterministic samplers"

**Seat's proposed fix.** Move the bridge to deployed pipelines (latent-diffusion change of variables, the Somepalli Gaussian-noise arm, the Jain et al. schedules) into §1 or §6. Shorten the Impact Statement to its broader consequences.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: All five listed items are on p. 9 and none is in the body (pp. 1-8).

What p. 9 says:
- Latent-diffusion bridge and Somepalli arm: "For latent diffusion this holds through a change of variables, for the latent codes of the training images and for deterministic samplers (Appendix C.1); this covers the arm of Somepalli et al. (2023a) that adds Gaussian noise to the text embedding during training".
- Jain et al.: "withholding guidance early (Jain et al., 2025)".
- Carlini adversary: "returns that image in one query with median probability 0.93 at h = 4 and 0.15 at h = 6 over our 48 conditions".
- Odd cycle: "midpoints along an odd cycle of pairs give every record on it to an adversary who holds none (Appendix A.1)".
- RK4: "in our positive control, fixed-step RK4 ended at the blend when the field was coded through logits and left it when coded in a blow-up coordinate".

Search of pp. 1-8: no hits for latent, change of variables, Somepalli 2023a, text embedding, Jain, the Carlini Sec. 5.3 adversary, 0.93, odd cycle, RK4 or positive control.
- The body cites Somepalli (2023b) only for replication (Sec. 1, p. 1) and Carlini (2023, Sec. 5.1) only as a copy criterion (Sec. 7, p. 8).
- Nothing in the body points to App. A.1 as a section or to the Impact Statement.

The items are backed in the appendices:
- App. A.1 runs pp. 16-18, not only pp. 16-17.
- The change of variables is summarised in A.1 on p. 16 and proved in App. C.1 on p. 36.
- Somepalli (2023a) and Jain et al. are on pp. 16-17.
- The self-weights 0.930 and 0.148 and the RK4 control are on p. 17.
- The odd-cycle formula is on p. 18.

Corrections to the finding:
- Length. Line boxes show 41 text lines in the left column and 43 in the right, against 55-line columns. That is about 1.5 columns, or about 830 words, not 1.25.
- The body has a generic version of the bridge, without the latent-diffusion transfer or the named studies. On p. 1: "Noise augmentation (Ho et al., 2022) noises a per-record conditioning signal with a known bandwidth, but we know of no deployed pipeline that then averages, guides or composes such labels". On p. 2: "A reduction of that share in a trained sampler ... comes from the fit, the finite cutoff or the discretisation".
- Substantive: Venue norms. I read the ICML 2027 call on icml.cc on 2026-12-18. It gives "8 pages for the main paper, with unlimited pages for references, the impact statement, and appendices". It asks for "a statement of the potential broader impact ... ethical aspects and future societal consequences". It sets no length or content cap and has no rule against circumvention. The seat is right that this is not an admissibility issue.

The ICML 2027 Author Instructions give the finding a firmer anchor than the seat used: "It is entirely up to the reviewers to decide whether they wish to consult any of the appendices ... if there is material critical to the evaluation of the paper, it needs to be included in the main body." Reviewers do see p. 9, since it sits before the references and is read for ethics flags. Still, an 830-word statement that makes technical scoping claims pointing to App. C.1 and F.2 is outside what the call describes.

Merits of the content. The bridge is mathematically sound. For any Gaussian path x = αx1 + σx0, put y = x/α and ς = σ/α. The probability-flow ODE is then dy/dς = −ς∇log q_ς(y), and CFG coefficients sum to one; this matches p. 36. So the bridge is real significance argument, but it carries only the reweighting results (Thms 5.1-5.2). It does not show that the blend regime of W1 is deployed, so "best argument for practical relevance (W1)" should be limited to reweighting. The seat's W1 fix already draws that line.

The privacy items (exposure numbers, odd-cycle reconstruction, RK4 as a non-mitigation, DP) are legitimate impact content. The part that is misplaced is the bridge paragraph, and that is what the proposed fix moves.

Source context: the non-conference branch of main_conf.tex keeps this bridge in Sec. 1 (Somepalli 2023a, Jain 2025). The conference build moved it out of the body.
- Smallest fix if it stands: In Sec. 1, "What the answer changes", after "A reduction of that share ... comes from the fit, the finite cutoff or the discretisation", add 2-3 lines. They should say that by the change of variables of App. C.1 this also holds for variance-preserving latent diffusion with deterministic samplers, at the latent codes of the training images. So it covers the Gaussian text-embedding-noise arm of Somepalli et al. (2023a) and guidance withheld up to a fixed time (Jain et al., 2025), for the reweighting results only (App. A.1).

Page 8 is full, so offset these lines by trimming appendix pointers in the same paragraph (cf. W3).

In the Impact Statement, replace the sentences from "Randomising the conditioning" to "neither study measures the copy share" with a one-line pointer to Sec. 1. Keep the privacy consequences.

## Reviewer 1 (methodology)

### W1 (minor) — Figure 4, panels (b) and (c) and caption (p. 23)

**Finding.** Panels (b) (saddle) and (c) (source) are labelled with a null basin for the whole tie, Pr(X1 = z) = 0. The caption also says that the eigenvalue signs at a profile decide whether a blend has positive probability. Theorem 5.4(b) proves less: only the set of sources that converge to z through that particular profile is null. Pr(X1 = z) sums the basins of all profiles at the tie, and the paper itself says a tie can carry several profiles (Contribution 2). A tie with one sink profile has positive probability whatever its saddle profiles do. So the label in panel (b) is false at such ties, and the caption's opening sentence is false at every tie with more than one profile.

**Seat's quote.** "null basin: Pr(X1 = z) = 0"

**Seat's proposed fix.** Relabel panels (b) and (c) as 'basin of this profile is null'. Rewrite the caption to say that the signs decide whether this profile's basin has positive measure, and that when every profile at z is hyperbolic and part (c) applies, Pr(X1 = z) > 0 exactly when some profile is a sink.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: I rendered p. 23 to check Figure 4. Panel (b) reads 'Saddle / one eigenvalue > 0 / null basin: Pr(X1 = z) = 0'. Panel (c) reads 'Source / two eigenvalues > 0 / null basin: Pr(X1 = z) = 0'. The caption opens 'The signs of the eigenvalues of Γ at a profile decide whether a blend has positive probability'. It defines 'the vermillion set is the basin of z' and ends 'In (b) and (c) the basin is null (Theorem 5.4(b))'. Theorem 5.4 (p. 6, restated p. 56) defines the basin per profile: 'its basin is the set of initial points with xt → z and βPL(xt − tz) → ξ⋆'. Part (b) concludes only 'the basin is Lebesgue-null'. Pr(X1 = z) appears only in (c), which needs every profile hyperbolic plus the face condition. Contribution 2 (p. 2) says the central profile 'need not be the only one'. The figure is cited only from the proof sketch on p. 56, and no nearby text qualifies the labels.
- Substantive: The finding is correct. The paper's own headline example contradicts the labels. For the conjunction above wc, Step 5 of the proof of Proposition 5.5 (p. 65) gives the profiles 0 and ±ζu, 'where Fw crosses upwards'. So ±ζu each have a positive eigenvalue, yet Pr(X1 = 0) > 0 by Theorem 5.3(a). The labels also fail for a second reason the finding omits. Even when the non-sink profile is the only one, Pr(X1 = z) = 0 needs the face condition of 5.4(c) to rule out profiles escaping to infinity, so 5.4(b) alone never gives the label. One clause overstates: the caption's first sentence is not false at every tie with several profiles. It fails where a sink and a non-sink coexist, or where (c) fails. When all profiles are of one kind and (c) holds, the per-profile signs happen to give the right answer.
- Smallest fix if it stands: In panels (b) and (c), replace 'null basin: Pr(X1 = z) = 0' with 'basin of ξ⋆ is null'. In the caption, write 'the vermillion set is the basin of ξ⋆'. Replace the first sentence with: 'The signs of the eigenvalues of Γ at a profile decide whether its basin has positive measure; under Theorem 5.4(c), Pr(X1 = z) > 0 exactly when some profile is a sink.'

### W2 (minor) — Appendix C.7, paragraph 'Scope of Theorem 5.4' (p. 57), against Step 2 of the proof of Theorem 5.4(d) (p. 62); Contribution 2 (p. 2)

**Finding.** The scope remark says wc is exactly where the common equilibrium of (d) becomes a sink only in symmetric configurations, and only sufficient elsewhere. Contribution 2 draws the same line. Step 2 of the proof contradicts this. By congruence with D^(-1/2), it shows that Gamma_w(xi*) is negative definite on L if and only if w > wc = lambda_max(D^(-1/2) Cav D^(-1/2)), and this holds in every configuration that (d) covers. The threshold is therefore exact for xi* becoming a sink everywhere. What is only sufficient, in symmetric and asymmetric configurations alike, is w > wc as a condition for Pr(X1 = z) > 0, because another profile at z may be a sink below wc. The remark understates a proved result and puts the real limitation on the wrong axis.

**Seat's quote.** "In symmetric configurations, such as a regular simplex, wc is exactly where the common equilibrium of (d) becomes a sink"

**Seat's proposed fix.** State that for xi* the threshold is exact in every configuration that (d) covers (Step 2). As a threshold for Pr(X1 = z) > 0 it is sufficient, and exact when no other profile at z is a sink. Align Contribution 2 with this.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: The 'Scope of Theorem 5.4' paragraph (p. 57) reads: 'In symmetric configurations, such as a regular simplex, wc is exactly where the common equilibrium of (d) becomes a sink; elsewhere the wc of (d) is sufficient for that, not exact.' Step 2 of the proof of 5.4(d) (p. 62) reads: 'Congruence by D^{-1/2} preserves definiteness, and D^{-1/2}Γw(ξ⋆)D^{-1/2} = D^{-1/2}Cav D^{-1/2} − wI_L. So Γw(ξ⋆) ≺ 0 on L exactly when w > wc.' Theorem 5.4(d) assumes D ≻ 0; the source has `\succ0`, which the text layer garbles. Contribution 2 (p. 2) reads: 'In symmetric configurations its matrix threshold is exact for the central profile ξ = 0, which need not be the only one; elsewhere it is sufficient.' No passage reconciles the remark with Step 2.
- Substantive: The finding is correct. Step 1 gives Γw(ξ⋆) = Cav − wD, with ξ⋆ independent of w. Cav and D are symmetric and D ≻ 0, so by Sylvester's law of inertia Γw ≺ 0 exactly when w > λmax(D^{-1/2}Cav D^{-1/2}). No symmetry is used. The paper's own rectangle is an example. It has two product priors with equal coefficients (1+w)/2 and the uniform prior, and Lemma F.1 gives M(0) = 0, so (d) covers it. It is not a regular simplex, yet ξ = 0 is a sink exactly for w > 1/sinh²(1/2) = 3.68 = wc and a saddle at w = 1 (p. 79). Where the hypotheses of (d) fail, wc is undefined, so no reading of 'elsewhere' rescues the sentence. The real limitation is as the finding says: another profile at z could be a sink below wc. That makes w > wc only sufficient for Pr(X1 = z) > 0, independently of symmetry. The remark understates the result rather than overstating it.
- Smallest fix if it stands: Scope paragraph: 'In every configuration covered by (d), wc is exactly where the common equilibrium ξ⋆ becomes a sink (Step 2); as a threshold for Pr(X1 = z) > 0 it is sufficient, and exact when no other profile at z is a sink.' Contribution 2: 'Its matrix threshold is exact for the common equilibrium, which need not be the only profile, and sufficient for a blend.'

### W3 (minor) — Table 3, glossary row on guidance scales below one (p. 14); Appendix B.3 (p. 32); hard-conditioning columns of Table 1 (p. 3)

**Finding.** The glossary row credits Theorem 5.1 with negative guidance without the positive-prior hypothesis that Theorem 5.1 needs. Appendix B.3 says the h = 0 case is not analysed, and Table 1 says nothing about it. My computation shows that this open case blends. Take two atoms at -1 and +1, identifying labels, h = 0, conditioning on the label of +1, and a uniform unconditional prior. In log-time the guided field is x' = (1+w) + |w| tanh(beta x) - x. As beta grows, on x < 0 this tends to 1 + 2w - x. So for -1 < w < -1/2 the off-atom point 1 + 2w attracts every source below a separatrix, and at w = -1/2 those sources end at the tie 0. My CPU-only integration (Radau, rtol 1e-10, separatrix found by bisection) sends 0.251, 0.358 and 0.447 of N(0,1) sources to -0.2, -0.5 and -0.8 at w = -0.6, -0.75 and -0.9. At w = -0.3 and -0.45 no source ends off the atoms.

**Seat's quote.** "a convex combination of the conditional and the unconditional field, covered by Theorem 5.1"

**Seat's proposed fix.** Qualify the row as 'with positive priors, e.g. h > 0'. Add the two-atom example to Appendix B.3 and to the hard-conditioning columns of Table 1, stating that at h = 0 the flow blends for -1 < w <= -1/2.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: The Table 3 glossary row (p. 14) reads: 'guidance with w ∈ [−1, 0) | ... weak or negative guidance: a convex combination of the conditional and the unconditional field, covered by Theorem 5.1'. It does not say h > 0. Theorem 5.1 needs Π on P_N^+, and its part (e) (p. 41) reads 'Let h > 0 and −1 ≤ w < 0'. Appendix B.3 (p. 32) reads: 'For w ∈ [−1, 0) the field is a positive combination, but the priors are not positive; we do not analyse it.' I rendered Table 1 (p. 3). In the row 'Positive field mixtures, e.g. label averaging, guidance w ∈ [−1, 0)', both hard columns address only label averaging. They read 'label averaging: the weighted average of the atoms, every source (5)' and 'class-label averaging ... charges a two-class tie', with no entry and no '–' for negative guidance. Section 8 lists 'Hard conditioning beyond the conjunction (Appendix B.3)' as not covered, and the main-text mentions say 'with positive priors' (p. 2). Only the glossary row drops the qualifier.
- Substantive: I verified this independently. The hard field is (1−x)/ε. The uniform unconditional field is (tanh(βx) − x)/ε, since the posterior log-odds are 2βx. So in τ the guided field is ẋ = (1+w) + |w|tanh(βx) − x. On x < 0 it tends to 1 + 2w − x. Its fixed point (1+w)(+1) + |w|(−1) lies in the cell of −1 exactly when w < −1/2. I ran my own CPU-only Radau integration (rtol 1e-10, atol 1e-13, bisection on x0; end times τ = 9, 12 and 14 give identical separatrices). Under N(0,1) it sends 0.2513, 0.3577 and 0.4474 of the sources to −0.2, −0.5 and −0.8 at w = −0.6, −0.75 and −0.9. At w = −1/2 it sends 0.1599 to the tie 0. At w = −0.3 and −0.45 every tested source ends at +1. The seat's numbers are reproduced. So at h = 0 negative guidance can blend, which fits the abstract's 'under hard conditioning a fixed average of two fields already blends'. The proposed Table 1 wording 'blends for −1 < w ≤ −1/2' holds only for this symmetric two-atom example; the range depends on the configuration.
- Smallest fix if it stands: Qualify the glossary row: '... covered by Theorem 5.1 when h > 0; at h = 0 not covered (Appendix B.3)'. Optionally, replace 'we do not analyse it' in B.3 with the two-atom example: off-atom endpoint 1 + 2w with positive probability for −1 < w < −1/2, and the tie at w = −1/2. The hard identifying-label column of that Table 1 row could then say 'can blend (App. B.3)'.

### W4 (minor) — Section 5 template, step (S1) (p. 4), against Lemma C.2 (p. 40) and Lemma C.3 (p. 40)

**Finding.** Step (S1) delegates its hypotheses to 'the continuity and limit-point conditions on m-bar of Lemma C.2' and leaves out one of them: Lemma C.2 also assumes |m-bar| <= M-bar. Step 1 of the proof of Lemma C.2 uses that bound, and Lemma C.3 assumes it too. Without it, (S1) is false. A trajectory can drift to infinity with finite kinetic energy (x(tau) = log tau is an example), while the limit-point condition holds vacuously because it only constrains convergent sequences. The template's setting, 'a combination, possibly signed, of posterior means', does not rule out unbounded coefficient schedules. No result changes, because every theorem in the paper uses bounded coefficients and posterior means lie in conv A.

**Seat's quote.** "(S1) Convergence. Under the continuity"

**Seat's proposed fix.** State (S1) for bounded m-bar, and list its hypotheses in one main-text line: measurable in tau, continuous in x, bounded, and the limit-point condition.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: I rendered the template box on p. 4. It reads: 'Each field below reads ẋ = m̄ − x in τ, where m̄ is a combination, possibly signed, of posterior means ... (S1) Convergence. Under the continuity and limit-point conditions on m̄ of Lemma C.2, ∫^∞|ẋ|² dτ < ∞ implies x(τ) → z ∈ C′.' Lemma C.2 (p. 40) reads: 'Let m̄(x, τ) be measurable in τ, continuous in x and bounded by M̄'. Step 1 of its proof uses the bound: '|x(τ)| ≤ X' with X = max{|x(τ0)|, M̄}. Lemma C.3 also assumes '|m̄| ≤ M̄'. The main text never states the bound.
- Substantive: The finding is correct for (S1) as literally stated. A counterexample in d = 1 with atoms ±1: m̄(x,τ) = tanh(βx) + φ(x − log τ)(log τ + 1/τ − tanh(β log τ)), where φ is a smooth bump on (−1/2, 1/2) with φ(0) = 1. Then x = log τ is the unique solution, ∫ẋ² = ∫τ^{-2} < ∞, and x → ∞. m̄ is smooth in x, and the limit-point condition holds because for any x_n → z the bump eventually vanishes. The finding's 'holds vacuously' is loose, since the condition does constrain m̄ on bounded sets, but its conclusion stands. No result is affected. Posterior means lie in conv A, and every field in Section 5 has bounded coefficients (Thm 5.2(c): w ≤ w̄). No counterexample is shown inside the template's own setting. So this is a precision slip in the main-text summary.
- Smallest fix if it stands: Rewrite (S1) as: 'If m̄ is bounded and satisfies the measurability, continuity and limit-point conditions of Lemma C.2, then ∫^∞|ẋ|² dτ < ∞ implies x(τ) → z ∈ C′.'

### W5 (minor) — Corollary 5.6(a) and its appendix proof; Theorem C.14 (p. 69)

**Finding.** Corollary 5.6(a) is stated for every w <= wc, which includes w < 0. Its appendix proof is 'This is Theorem C.14', but Theorem C.14 assumes 0 <= w <= wc. The main-text proof idea asserts that zeta = 0 is the only profile below wc without showing this for w < 0. The gap closes quickly. Let g(zeta) = (tanh(zeta+B) + tanh(zeta-B))/2 = sinh(2 zeta)/(cosh(2 zeta) + cosh(2B)). Then g <= tanh on zeta >= 0, so F_w = g + |w|(tanh - g) > 0 on (0, infinity) for w < 0. F_w is odd, and F_w'(0) = sech^2 B + |w| tanh^2 B > 0. So zeta = 0 is the only profile, it repels, and Theorem 5.4(c) applies.

**Seat's quote.** "Assume the conjunction with 0 ≤ w ≤ wc"

**Seat's proposed fix.** Add the argument above as a step in the proof of (a). Alternatively, restrict (a) to 0 <= w <= wc and treat w < 0 in a remark.

**Check (textual and merits): partly_confirmed**, severity overstated, confidence high.

- Textual: Corollary 5.6(a) (p. 7, restated p. 69) reads: 'If w ≤ wc, the initial points with xt → z form a Lebesgue-null set'. The appendix proof (p. 69) says: 'Step 1 (part (a)). This is Theorem C.14.' Theorem C.14 (p. 69) and Lemma C.12 (p. 67) read: 'Assume the conjunction with 0 ≤ w ≤ wc'. Neither Proposition 5.5(c) nor eq. (11) restricts the conjunction to w ≥ 0, so (a) includes w < 0, which the cited proof does not cover. The finding's second claim is wrong, though. It says the main-text proof idea asserts that ζ = 0 is the only profile below wc without showing it for w < 0. Step 5 of the proof of Proposition 5.5 (p. 65) states 'for w ≤ 1/sinh²B it is the only profile'. This follows from the closed form (21) on p. 22, Fw = 2tanh ζ(cosh²ζ − w sinh²B)/(cosh 2ζ + cosh 2B). (21) is an identity for every w, and its second factor is positive when w < 0. Step 1 of the same proof turns 'F′ > 0 at every profile' into a null basin via Theorem 5.4(c).
- Substantive: The finding's algebra is correct. I checked it numerically for B from 0.3 to 3 and w from −0.01 to −10. g = sinh 2ζ/(cosh 2ζ + cosh 2B) ≤ tanh ζ on ζ ≥ 0, Fw > 0 on (0, ∞), and Fw′(0) = sech²B + |w|tanh²B > 0. It does, however, re-derive what (21) already gives. The w < 0 case is true and already proved in the paper. Proposition 5.5(a) applies directly to every w ≤ 0, because the intermediate (B = 0) field has coefficient −w ≥ 0. For w ∈ [−1, 0), Theorem 5.1(e) also covers it. Only the cross-reference in the appendix proof of Corollary 5.6(a) is incomplete.
- Smallest fix if it stands: In the proof of Corollary 5.6, Step 1: 'For 0 ≤ w ≤ wc this is Theorem C.14. For w < 0 the intermediate field has coefficient −w > 0, so Proposition 5.5(a) gives F′ > 0 at every profile and a null set of initial points with xt → z.' Alternatively, restrict (a) to 0 ≤ w ≤ wc.

### W6 (minor) — Appendix C.7, remark after the restated Theorem 5.4 (p. 56); Lemma C.3 (p. 40)

**Finding.** Lemma C.3 is a global statement. It assumes every trajectory converges and that the divergence integral diverges along every trajectory with an off-support limit, and concludes that the set of all such initial points is null. The remark applies it to a single profile with tr Gamma > 0, while another profile at the same tie with tr Gamma <= 0 may violate the global hypothesis. The localised version is true, because the Liouville argument works on any measurable set of initial points along which the integral diverges. However, it is neither stated nor proved, so the reader must reconstruct it.

**Seat's quote.** "Lemma C.3 uses only Θ = tr Γ: a profile with tr Γ > 0 already has a null basin."

**Seat's proposed fix.** State Lemma C.3 for an arbitrary measurable set E of initial points: if the divergence integral diverges along every trajectory from E and those trajectories converge, then E is null. Cite this form wherever a single profile is treated.

**Check (textual and merits): confirmed**, severity overstated, confidence high.

- Textual: The remark on p. 56 reads: 'Lemma C.3 uses only Θ = tr Γ: a profile with tr Γ > 0 already has a null basin. Theorem 5.4(b) also covers saddles with tr Γ ≤ 0'. Lemma C.3 (p. 40) is global: '... along which every trajectory converges. Suppose that along every trajectory whose limit is not an atom, ∫ div f → +∞ ... Then the initial points ... whose limit is not an atom form a Lebesgue-null set.' No localised version is stated anywhere. Theorem 5.4(b) is proved with Lipschitz graphs, not volume (Step 7, p. 61). Appendix F.2 (p. 79) again uses the trace test per profile: 'where the trace test of Lemma C.3 is silent'.
- Substantive: The finding is correct. A profile with tr Γ < 0, at the same tie or any other, breaks the global hypothesis (25), so the lemma as stated cannot be applied to one profile. The localised version is true. The proof uses only three facts: Jn → ∞ on E, E is Borel, and Φn(K0) is bounded. So it runs unchanged on the Borel basin of ξ⋆. Along that basin Θ → tr Γ(ξ⋆) > 0, because the off-S posterior mass vanishes and the posterior conditioned on S tends to πk(ξ⋆) (Steps 1–3 of the proof of Theorem 5.4). The stakes are low. No result uses the remark. For hyperbolic profiles, tr Γ > 0 forces a positive eigenvalue, so Theorem 5.4(b) already gives the null basin. Only non-hyperbolic profiles with tr Γ > 0 rely on the unstated localisation.
- Smallest fix if it stands: After Lemma C.3, add: 'The proof uses (25) only on E, so the conclusion holds for any Borel set of initial points whose trajectories converge off A and satisfy (25).' In the p. 56 remark, write 'the volume argument of Lemma C.3, run on the basin of one profile, uses only Θ = tr Γ'.

### W7 (minor) — Proposition C.8(b) (p. 65)

**Finding.** In Proposition C.8(b) the interval Is is open, so its two endpoints are among the values sneg not in Is. For those values the first sentence asserts a single profile with F' > 0 and Pr(X1 = z) = 0. The next sentence says a profile is degenerate at the endpoints, so the restatement contradicts itself at two points. The main-text Proposition 5.7 ('every other sneg but at most two') and the Table 15 caption ('outside its closure') are correct.

**Seat's quote.** "it has one profile, with F ′ > 0, and Pr(X1 = z) = 0"

**Seat's proposed fix.** Write 'For sneg outside the closure of Is ...' in Proposition C.8(b).

**Check (textual and merits): refuted**, severity overstated, confidence high.

- Textual: This finding comes from a text-layer artifact. manuscript.txt reads 'For sneg ∈/ Is it has one profile', but the extraction dropped an overline. The rendered PDF (p. 65, Proposition C.8(b), checked at 300 dpi) reads: 'For s_neg ∉ Ī_s it has one profile, with F′ > 0, and Pr(X1 = z) = 0. At the two endpoints of I_s a profile is degenerate.' The bar over I_s denotes the closure, and the source agrees (main_conf.tex l. 5207: s_{\mathrm{neg}}\notin\overline{I_s}). The statement therefore already says 'outside the closure'. It matches Proposition 5.7 (p. 7: 'probability 0 for every other sneg but at most two, at which a profile is degenerate') and the Table 15 caption (p. 80: 'outside its closure the probability is 0, and at its endpoints a profile is degenerate').
- Substantive: With the closure, part (b) is consistent; it is in fact the wording the reviewer proposes. I checked it numerically at B(ppos), B(pneg) = 2, 1/4. The zeros of Q_s give I_s = (3.407, 6.055) at s = 0.91, (3.827, 8.129) at s = 1 and (11.25, 88.31) at s = 3, all matching Table 15. At s = 0.5, Q_s has no positive zero, which matches the 'none' cell. At s = 0.91, s_neg = 4.73 gives three profiles, with F′ = 0.485, −0.475 and 0.958. s_neg = 2, 3.36, 6.11 and 8 each give one profile with F′ > 0. At the two endpoints the second zero is a tangency, the degenerate profile.

### W8 (minor) — Table 6 (p. 24), row 'Positive prompt for a, negative prompt for b, unconditional base', column 'Intermediate field'

**Finding.** In the recipe vunc + s(vpos - vunc) - sneg(vneg - vunc), the intermediate field vunc (B = 0) has coefficient 1 - s + sneg. That coefficient is negative when s > 1 + sneg, and then the cell's reason ('subtracted field is the extreme one') is false. The (3, -1, -1) recipe of Appendix F.2 (p. 79) is such a case. The verdict 'no' is still right, because only vpos is then added (Proposition 5.5(b)). The stated reason, however, would mislead anyone applying the rule to other recipes.

**Seat's quote.** "subtracted field is the extreme"

**Seat's proposed fix.** Replace the cell with: 'no subtracted field between two added ones: vneg is subtracted; vunc is added if s < 1 + sneg, otherwise subtracted'.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Table 6 (p. 24) reads as the reviewer quotes. Row 'Positive prompt for a, negative prompt for b, unconditional base, vunc + s(vpos − vunc) − sneg(vneg − vunc)'; Intermediate field: 'subtracted field is the extreme one'; Blend: 'no, probability 0 (Prop. 5.5(b))'. Elsewhere the paper states the coefficients correctly. p. 65: 'coefficients 1 − s + sneg, s and −sneg'. p. 7: 'can blend only if 0 < B(pneg) < B(ppos) and 1 − s + sneg > 0'. p. 79: 'A positive prompt for a and a negative prompt for b (B = ±2) give probability 0, both with an unconditional base, coefficients (3, −1, −1)', i.e. s = 3, sneg = 1 and an unconditional coefficient of −1. Figure 5(a) (p. 25), row 'Prompt a, negative prompt b', draws this recipe with both the B = −2 bar and the B = 0 bar below the baseline, i.e. subtracted. The paper's own figure therefore contradicts the table cell.
- Substantive: The finding is correct. The order is B(ppos) > 0 = B(unc) > B(pneg), with c1 = s, c2 = 1 − s + sneg and c3 = −sneg < 0. Proposition 5.5(b) gives F′ > 0 at every profile through c3 ≤ 0, whatever c2 is, so the verdict 'no' stands. When s > 1 + sneg, however, vunc is also subtracted and lies strictly between the other two fields. The caption's necessary condition is then met, and the 'no' comes from the c3 clause, not from the reason in the cell. Numerics at B = ±2: (3, −1, −1), (7.5, −3.5, −3) and (10, −8, −1) each give one profile, with F′ = 1.66, 1.86 and 1.90. In 3000 random recipes with B(pneg) < 0, no profile has F′ ≤ 0. Read charitably ('the negative-prompt field is the extreme one, so c3 < 0'), the cell gives a valid reason. Under the heading 'Intermediate field', though, it implies that vunc is added, which is false in the regime the paper itself uses. Small flaw in the reviewer's fix: 'otherwise subtracted' is wrong at s = 1 + sneg, where vunc has coefficient 0.
- Smallest fix if it stands: Replace the cell with: 'unconditional, B = 0, coefficient 1 − s + sneg (subtracted when s > 1 + sneg); the extreme field vneg is subtracted'.

### W9 (minor) — Figure 5(a), guidance row and caption (p. 25)

**Finding.** The guidance row reads 'fixed or scheduled', with entry 0 citing Theorem 5.2(a),(c). The caption says that when the cited theorem forces zero, the result holds for the entire class. Theorem 5.2(c) covers only bounded nonnegative schedules of bounded variation, as the abstract and Section 5.2 state. The figure therefore claims the zero for schedules that the theorem does not cover.

**Seat's quote.** "When the cited theorem forces zero, the result holds for the"

**Seat's proposed fix.** Relabel the row as 'fixed, or a bounded nonnegative schedule of bounded variation'.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Figure 5(a) (p. 25) has the row 'Guidance, w ≥ 0, fixed or scheduled' with the entry '0 (Thm 5.2(a), (c))'. Its caption says: 'When the cited theorem forces zero, the result holds for the entire class; the bars illustrate one choice'. Theorem 5.2(c) (p. 5) requires 'w : [0, 1) → [0, w̄] measurable and of bounded variation on some [t0, 1)'. The paper states this restriction in several places. The abstract has 'bounded nonnegative guidance schedules of bounded variation'. The Table 1 row (p. 3) reads 'Guidance w ≥ 0, fixed or a bounded nonnegative schedule of bounded variation'. p. 22 says 'part (c) covers bounded nonnegative schedules of bounded variation near the endpoint'. Section 8 (p. 8) says schedules 'that are unbounded, of unbounded variation near t = 1 ... are not covered'.
- Substantive: The finding is correct. The row label, together with the caption's 'entire class', asserts the zero for every nonnegative schedule. That class is strictly larger than the one Theorem 5.2(c) covers, and Section 8 explicitly excludes the difference. The defect is one of scope: the figure claims more than the theorem proves, not that the zero is false. Nonnegativity is already carried by 'w ≥ 0'. What the label lacks is boundedness and bounded variation near t = 1.
- Smallest fix if it stands: Relabel the row with the Table 1 wording: 'Guidance, w ≥ 0, fixed or a bounded schedule of bounded variation'.

### W10 (minor) — Figure 2(b) caption (p. 6)

**Finding.** The caption says the Table 18 computations collapse on the near-threshold law. The near-threshold points are actually tabulated in Table 19, whose caption says they are the near-threshold points of Figure 2(b); Table 18 uses a coarser grid of strengths. The data themselves are right: I reproduced both tables independently.

**Seat's quote.** "exact-flow computations (Table 18) collapse on that law"

**Seat's proposed fix.** Cite Table 19, or Tables 18 and 19.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: The Figure 2(b) caption (p. 6) says: 'exact-flow computations (Table 18) collapse on that law'. Table 18 (p. 84) has only w/wc ∈ {≤0.9, 1.1, 2, 10} and w ∈ {1, 3}. Table 19 (p. 85) has δ = 0.3 down to 0.0003, and its caption says 'These are the near-threshold points of Figure 2(b)'. Appendix F.2 (p. 78) is correct: 'Table 18 lists the probabilities at w/wc ≥ 1.1 shown in Figure 2(b), and Table 19 the near-threshold ones.' The same incomplete pointer appears again on p. 24: 'grows linearly just above it, as the formal law ... predicts (Figure 2(b), Table 18)'. Most Table 18 points do not lie on the law: at B = 1, w/wc = 10, P0 = 0.991 against a law value of 4.65.
- Substantive: The reviewer's side remark that the data are right holds. I ran a one-dimensional exact-flow spot check using Algorithm 1's stopping rules, Radau and bisection. Table 18: B = 1 at 1.1wc gives 0.0504 and at 2wc gives 0.4059; B = 2 at 2wc gives 0.1824. Table 19 ratios: B = 1, δ = 0.01 gives 0.9975; B = 2, δ = 0.1 gives 0.9825; B = 3, δ = 0.3 gives 0.9546. All six match the printed values. The defect is only the cross-reference, which occurs twice.
- Smallest fix if it stands: Cite 'Tables 18 and 19' in the Figure 2(b) caption and in the p. 24 sentence.

### W11 (minor) — Appendix F.2, handoff audit totals (p. 89) and decision count (p. 86)

**Finding.** Some audit totals check out. The 59,390 handoffs decompose as stated, and 19,129 + 40,261 also equals 59,390. The split into midpoint and atom endpoints, however, cannot be rebuilt. The reported per-run midpoint counts give 5,709 for the selected pairs and 1,224 for the random pairs. That leaves 12,196 for the four sensitivity runs, whose class counts are not reported. The 95,232 source decisions compared have no breakdown either. My reconstruction from the run descriptions gives 184 x 512 = 94,208, two blocks of 512 short, possibly because of a run I could not identify. No conclusion depends on these numbers.

**Seat's quote.** "(19,129 midpoint, 40,261 atom)"

**Seat's proposed fix.** Add a per-run table with columns for pairs, strengths, sources, handoffs, midpoint, atom, unresolved and decisions compared.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: p. 86 gives the selected-pair midpoint counts '109, 917, 2075 and 2608 at w/wc = 1.1, 2, 5, 10' and the random-pair counts '41 ... 309 ... 874', with 'one additional source ... unresolved'. It also says 'Of the 95,232 source decisions compared, 59,390 reached a pair handoff', and that 'The same-source classes also agree across all eight pairs' when the tolerances change, 'at the tested strengths w/wc = 0.9, 1.1, 2, 5, 10'. p. 89 gives 'Every one of the 59,390 stored pair handoffs (20,464 selected, 6,683 random, 9,244 and 9,390 in the handoff- and integration-tolerance sensitivity runs and 6,749 and 6,860 in their large-w runs) ... (19,129 midpoint, 40,261 atom)'. The 'large-w runs' are mentioned nowhere else, and no strengths are given for them. No run has its decisions or its midpoint/atom split reported. Figure 9(b) (p. 90) shows the selected pairs at seven strengths: 0, 0.5, 0.9, 1.1, 2, 5 and 10.
- Substantive: The arithmetic reproduces. The handoffs sum to 59,390, and 19,129 + 40,261 = 59,390. The selected and random midpoints are 5,709 + 1,224 = 6,933, which leaves 12,196 for the sensitivity runs. 95,232 = 186 × 512. Counting 8 pairs × 7 strengths (selected), 12 × 4 (random) and two tolerance variants of 8 × 5 gives 184 blocks = 94,208, which is 1,024 short, as the reviewer says. Two further gaps the text leaves open. (1) If both tolerance variants repeat the selected grid with the same classes, as p. 86 states, they hold 2 × 5,709 = 11,418 midpoints, not 12,196. (2) Each large-w run (6,749 and 6,860 handoffs) is larger than one 8-pair block of 4,096 decisions, so it must span strengths the text never names. No conclusion depends on these numbers.
- Smallest fix if it stands: Name the strengths of the two large-w runs. For each run, give the number of source decisions and the midpoint/atom counts, in one sentence or a six-row table.

### W12 (minor) — Assumption 1(iii) (p. 4), against the Table 1 caption (p. 3), Section 5.5, Lemma B.3 and Theorem B.7 (Appendix B.3)

**Finding.** Assumption 1 is labelled 'Standing', and its part (iii) requires pairwise distinct labels. The proof of Fact A.1(b) uses (iii) explicitly (p. 29). Yet the last column of Table 1, Section 5.5, Lemma B.3 and Theorem B.7 all work with labels shared by several examples. The paper never says where (iii) is replaced, or which results survive without it.

**Seat's quote.** "Hard: h = 0, at identifying labels or at class labels shared by several"

**Seat's proposed fix.** Make (iii) a named hypothesis of Sections 4 to 5.4. At Section 5.5 and before Lemma B.3, state that it is replaced by the class-label setting.

**Check (textual and merits): partly_confirmed**, severity fair, confidence high.

- Textual: The core point holds. p. 4: 'Assumption 1 (Standing) ... (iii) Labels identify: y^i ≠ y^j for i ≠ j.' p. 29: 'By Assumption 1(iii) the event {Y = y^i} equals {I = i}.' Shared labels appear in: the Table 1 caption and last column (p. 3: 'Hard: h = 0, at identifying labels or at class labels shared by several'); Section 5.5 (p. 6: 'Under hard conditioning on class labels the threshold disappears'); and Appendix B.3 (p. 30: 'S_k = {i : y^i = c_k} (Lemma B.3)'; p. 31: 'Theorem B.7 (Hard conjunction with labels covering several examples; local)'). Nowhere does the paper say that (iii) is relaxed. Two details are wrong. Lemma B.3 (p. 28, Appendix B.1) holds for any probability vector p and involves no shared labels; only the opening of B.3 cites it. And the results that need (iii) already say so: Theorem 5.2(b), (b′) say 'at an identifying label y^i', Theorem B.5 says 'at identifying labels', and so do the Table 1 column headings.
- Substantive: No result is wrong; the issue is how assumptions are tracked. The positive-prior results (Theorems 5.1–5.4, Proposition 5.5) depend only on priors in P_N^+ and never use (iii). The hard class field, v_p with p uniform on S_k, follows from Bayes' rule and Lemma B.3 without (iii). Only Fact A.1(b) and the results built on it (Theorem 5.2(b), (b′) and Theorem B.5) need (iii). The reviewer's fix is partly misdirected. Making (iii) a hypothesis of Sections 4 to 5.4 would restrict label-free results needlessly; Table 1's shared-label column itself cites 'Thm. 5.1 on the class'. And 'before Lemma B.3' should be 'at the start of Appendix B.3'.
- Smallest fix if it stands: After Assumption 1, add: '(iii) is used only in Fact A.1(b), Theorem 5.2(b), (b′) and Theorem B.5; the last column of Table 1, the class-label remark of Section 5.5 and Appendix B.3 replace it by classes S_k = {i : y^i = c_k}.'

### W13 (minor) — Appendix A.3 (p. 21), second sufficient condition for template step (S2)

**Finding.** The second sufficient condition requires 'Theta >= 0 and Theta bounded below' on a subset of each late unit interval. Every nonnegative function is bounded below, so the condition collapses to Theta >= 0. That does not make the integral of beta*Theta - d diverge: Theta identically 0 is a counterexample. The argument in Appendix C.4 (p. 43) actually uses a positive lower bound on good times of measure at least 1/2 per unit interval.

**Seat's quote.** "or if Θ ≥ 0 and Θ is bounded below on a subset of each late unit interval of τ whose"

**Seat's proposed fix.** Write: 'Theta >= 0, and Theta >= c > 0 on a subset of each late unit interval whose measure is at least delta > 0'.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Appendix A.3, p. 21, verified on the rendered page: "In (S2) of the template in Section 5, the condition ∫^n(βΘ − d)dτ → +∞ along every trajectory with a limit z ∉ A holds, for instance, if lim inf Θ > 0 there, or if Θ ≥ 0 and Θ is bounded below on a subset of each late unit interval of τ whose measure is bounded below (Appendix C.4)." Table 5 on the same page uses the same idiom in the (S2) cell for Thm. 5.1: "Θ ≥ 0 an averaged covariance trace, bounded below on half of each late unit interval near off-support limits". The proof the sentence points to, C.4 Steps 5–6 (pp. 42–43), uses positive constants: κ_δ := min_{K_δ} V > 0; "at a good late time ... V ≥ κ_{r0/2}"; "the good times G_n ⊆ [n − 1, n] have measure at least 1/2 for large n"; and the integral is at least ½ κ_{r0/2} β(n − 1) − d(n − τ0). The paper never defines "bounded below" as "bounded below by a positive constant", though it uses the phrase that way throughout. Examples: the C.2 Step 2 header "the speed is bounded below away from the candidates" (meaning ≥ η_K > 0, p. 40), the C.4 Step 5 header (p. 42), and "ε is bounded below" (p. 70).
- Substantive: The finding is correct under the standard meaning of the phrase. Given Θ ≥ 0, "Θ bounded below on a subset" holds with bound 0, and "whose measure is bounded below" holds automatically because a measure is never negative. The stated criterion therefore reduces to Θ ≥ 0. With Θ ≡ 0 the integral equals −d(n − τ0) → −∞, so the criterion as written is not sufficient. The intended criterion does work: fix c, δ > 0 the same for every late interval, with Θ ≥ c on a set of measure ≥ δ in each interval and Θ ≥ 0 elsewhere. Then ∫_{n−1}^{n} βΘ dτ ≥ cδβ(n−1), where β(n−1) = e^{2(n−1)} − e^{n−1} grows exponentially, so the integral diverges. This is exactly what C.4 does, with c = κ_{r0/2} and δ = 1/2. The proof is sound and only the summary sentence is imprecise. The redundancy ("Θ ≥ 0 and bounded below", "measure bounded below") and the paper's consistent idiom make the intended meaning recoverable. So the seat report's remark that a reader "would apply a false criterion" overstates the practical risk. The finding names only Θ's bound, but the bound on the measure has the same defect.
- Smallest fix if it stands: p. 21: replace the clause with "or if Θ ≥ 0 and, for some constants c, δ > 0, Θ ≥ c on a subset of each late unit interval of τ of measure at least δ (Appendix C.4)". In Table 5's (S2) cell for Thm. 5.1, write "Θ ≥ κ > 0 on at least half of each late unit interval".

### W14 (minor) — Section 5 (p. 4); Table 4 caption (p. 15); Appendix C.3 opening (p. 40)

**Finding.** Section 5, the Table 4 caption and Appendix C.3 all say every result follows the two-step template, but several do not. Remark B.6 says (S1) is specific to positive priors, and the hard-conditioning Theorems B.5 and B.7, which Section 5 cites, use a convex-potential argument instead. The h = 0 parts of Theorem 5.2 rest on a Gibbs inequality. The positive-probability parts (Theorems 5.3(a) and 5.4(a), Corollary 5.6(b)) construct open basins and use no volume expansion.

**Seat's quote.** "All results of this section follow one two-step template"

**Seat's proposed fix.** Write 'The null-set results with positive priors follow one two-step template', and mark in Table 4 which lemma each result uses.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Three statements make the universal claim:
- p. 4: "All results of this section follow one two-step template, proved once in Appendix C.3."
- Table 4 caption, p. 15: "The intervention results all rest on Lemmas C.2 and C.3; they differ in how the energy and the divergence are controlled."
- C.3, p. 40: "All intervention proofs follow the same two steps: finite kinetic energy gives convergence, and volume expansion near off-support limits makes their basins null."
Two more statements on p. 21 do the same and are not cited by the seat: the Table 5 caption and "The interventions differ only in how (S1) and (S2) are verified".

The exceptions the seat names are all real:
- Remark B.6, p. 32: "The template (S1) of Section 5, whose limits lie in C′, is specific to positive priors."
- Theorem B.5 (pp. 31–32) is proved through the prox of a strongly convex ϕ_w, convexity of G^t_p and a one-sided monotonicity inequality.
- Theorem B.7 (pp. 32–33) is proved through concentration of the class posteriors, forward-invariant balls and Steps 2–3 of B.5.
- Theorem 5.2(b) and (b′) (pp. 49–50) rest on a "Gibbs bound" and a differential inequality: "xt → ai for every initial point".
- Theorem 5.3 uses barriers (pp. 51–53) and Theorem 5.4 a Lyapunov–Perron graph (p. 56).

The paper partly handles this:
- The template box on p. 4 ends "Composition is where (S2) fails".
- Table 5 marks (S2) "fails" for Thm. 5.3 and "replaced by the signs of the eigenvalues of Γ" for Thm. 5.4.
- "Scope of Theorem 5.4" (p. 57) says (S2) alone cannot exclude saddles.
- Table 4's own rows already list "a Gibbs inequality at h = 0" and, for B.5/B.7, "a proximal point of g; ...; local trapping balls". These rows contradict the caption, and they already supply the per-result marking that the proposed fix asks for.
- Substantive: The finding is correct. Only Theorems 5.1 and 5.2(a),(c) use both steps: energy, or Lemma C.4, with Lemma C.2, and then Lemma C.3. The composition results (Thms. 5.3–5.4, Prop. 5.5, Cor. 5.6, Prop. 5.7) keep (S1) through Lemma C.4 but replace (S2), and they do so for their null parts as well as their positive-probability parts:
- 5.3(b) uses a lower barrier (Steps 7–9).
- 5.4(b) uses a graph of positive codimension.
- 5.6(a) at w_c uses the cone estimate of Thm. C.14.
The hard-conditioning results use neither step: (5), Thm. 5.2(b),(b′) and Thms. B.5 and B.7, which Section 5 cites on pp. 5–6. Two small imprecisions in the finding:
- "Convex-potential" fits B.5 and B.7(a),(c), but B.7(b) is a plain local trapping argument.
- The seat's rewording, "The null-set results with positive priors follow one two-step template", is still too broad, since 5.3(b), 5.4(b), 5.5 and 5.6(a) are positive-prior null-set results proved without (S2).
- Smallest fix if it stands: p. 4: "Theorems 5.1 and 5.2(a),(c) follow one two-step template, proved once in Appendix C.3; the composition results keep (S1) (Lemma C.4) and replace (S2) by a barrier or profile analysis, and the hard-conditioning results ((5), Theorem 5.2(b), Theorems B.5, B.7) are proved directly (Remark B.6)." Narrow the Table 4 caption, the C.3 opening and the Table 5 caption and "differ only" sentence (p. 21) to the same scope. Table 4's ingredient column needs no change.

### W15 (minor) — Section 9, Conclusion (p. 8); Introduction (p. 2); Theorem B.7 with equation (22), Appendix B.3

**Finding.** The conclusion says the shared-label results cover no case with three or more fields. Theorem B.7, however, is stated for the generalised conjunction (22): K conditions with disjoint supports plus the unconditional field, that is, K + 1 fields for any K. A local result for three or more fields therefore exists. The Introduction's wording ('no global result and none for three or more fields') is ambiguous in the same way.

**Seat's quote.** "we have only local results, none for three or more fields"

**Seat's proposed fix.** Write: 'for shared labels we have only local results (Theorem B.7) and no global one'.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: The two passages:
- Conclusion, p. 8: "Under hard conditioning a two-field average already blends; for shared labels we have only local results, none for three or more fields."
- Introduction, p. 2: "with shared labels, where composition is deployed, the conjunction charges a tie for every w ≥ 0 (Section 5.5), a local result: there we have no global result and none for three or more fields."

The paper itself counts the conjunction as a combination of three or more fields:
- The same conclusion paragraph: "leaving the training set needs three or more fields with a subtracted one, ..., as in the conjunction above w_c".
- The abstract and Contribution 1: "The conjunction qualifies".
- Thm. 5.3's title, "Three fields can blend", and Table 5's "Thm. 5.3 (three fields)".

Equation (22), p. 30, defines the generalised conjunction (1 + w)Σ_k λ_k v_{p_k} − w v_{p_u} with K conditions. Theorem B.7, p. 32, is stated for "(22) with pairwise disjoint supports S_k (as for class labels)", w ≥ 0, and parts (b) and (c) hold for general K. The scope is stated correctly elsewhere:
- p. 2: "the operative results are Theorems B.5 and B.7, where it blends at every w ≥ 0 (locally for shared labels)".
- Table 1, p. 3, conjunction row, hard shared labels: "no global result for w > 0 (Thm. B.7)". The separate row "Three or more fields, constant coefficients" is "–".
- Limitations, p. 8: "Hard conditioning beyond the conjunction (Appendix B.3) ... not covered".
- Substantive: The finding is correct. For w > 0 even the two-class conjunction (1+w)(½v_{p1} + ½v_{p2}) − w v_{pu} combines three fields. Theorem B.7(b),(c) covers K + 1 fields for any K. So a local shared-label result for three or more fields exists, and both sentences contradict B.7 under the paper's own way of counting fields. The authors evidently meant "none for other constant-coefficient combinations of three or more fields", which is Table 1's "–" entry, but the wording omits "other". The seat's fix drops that true scope statement, so a better wording keeps it.
- Smallest fix if it stands: p. 8: "for shared labels we have only local results for the conjunction (Theorem B.7) and none for other combinations of three or more fields". p. 2: "there we have no global result, and none for other combinations of three or more fields".

### W16 (minor) — Section 7 (p. 8); Appendix A.4 (p. 24); Appendix F.2 (p. 78)

**Finding.** Section 7 says the exact field gives the midpoint a positive fraction for every one of the twenty CIFAR-10 pairs at 2wc. Per-pair fractions are reported only for the eight selected pairs (Figure 9). For the twelve random pairs only a pooled count is given (309 of 6144), which is compatible with some pairs having zero. The random pairs are there precisely to show that the selection does not decide the result.

**Seat's quote.** "fraction on twenty CIFAR-10 pairs"

**Seat's proposed fix.** Report the twelve per-pair fractions, or reword the claim as a positive pooled fraction.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Section 7, p. 8: "At 2wc the exact field also gives the midpoint a positive fraction on twenty CIFAR-10 pairs (d = 3072, B = 1; Appendix F.2), an uncertified illustration." This alone is ambiguous between per-pair and pooled. The per-pair claim is explicit in two places:
- A.4, p. 24: "On eight selected and twelve random CIFAR-10 pairs ..., the exact field gives the midpoint a positive fraction for every pair at 2wc".
- F.2, p. 78: "returns a positive midpoint fraction for every pair at 2wc: 917 of 4096 ... over the eight pairs selected for their margin and 309 of 6144 (0.050) over the twelve random ones."

The reported evidence:
- F.2, p. 86: "So that the selection does not decide the result, we also ran twelve of the other 73 pairs, drawn at random ... For these twelve pairs, 41 of 6144 pair–source combinations reach the midpoint at 1.1wc, 309 at 2wc and 874 at 5wc".
- Figure 9, p. 90, shows per-pair curves for the "eight selected CIFAR-10 pairs" only.
- I checked all Table 1–21 captions and the F.2 text, including the handoff check on p. 89, which gives only the pooled "6,683 random" handoffs. There is no per-pair count for the twelve random pairs.
- Substantive: The twelve random pairs share 512 sources each (6144 = 12 × 512). A pooled count of 309 is compatible with one or more pairs at 0/512, for example all 309 falling in eleven pairs. So the PDF does not show the per-pair claim made on pp. 24 and 78. This is a gap in reported evidence, not a correctness error. Cor. 5.6(c) ("whatever its priors are off {a, b}") predicts Pr(X1 = z) > 0 for every such pair at 2wc, so a zero count out of 512 would reflect finite sampling, not contradict the theory. The stakes are limited because Section 7 already calls this "an uncertified illustration".
- Smallest fix if it stands: In F.2 (p. 86), add the twelve per-pair midpoint counts out of 512 at 2wc, or at least their minimum. Failing that, replace "for every pair" on pp. 24 and 78 with a pooled statement for the random pairs (309 of 6144).

## Reviewer 2 (domain)

### W1 (minor) — §5.2 Theorem 5.2(b), p.5; Table 1 (hard identifying, guidance cell), p.3; §1 and §2; App. A.2, p.19 (credit given only in App. C.1, p.37, and on p.22)

**Finding.** At fixed w > 0, the hard-label collapse of Theorem 5.2(b) already follows from Liu & Zuazua (2026, Theorem 2.5 and Corollary 3.7), as App. C.1 concedes. The main-text theorem, the Table 1 cell and A.2 give no credit, although the conjunction cell in the same column does. §1 and §2 say Liu & Zuazua leave open which limits are reached, but in this nested-support case Corollary 3.7 decides it.

**Seat's quote.** "guidance with a fixed w ≥ 0 sends every initial point to ai"

**Seat's proposed fix.** After Theorem 5.2, in the Table 1 cell and in A.2, add: for fixed w > 0, (b) also follows from Liu & Zuazua (2026, Thm 2.5, Cor 3.7; App. C.1); what is new is the explicit bound and (b′). Qualify 'leave open which limits are reached' in §1 and §2.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Confirmed. In the main text, Thm 5.2(b) (p.5) reads 'Under hard conditioning at an identifying label y^i, guidance with a fixed w ≥ 0 sends every initial point to a_i' and has no attribution. In Table 1 (p.3, page rendered), the hard-identifying guidance cell reads 'the identified atom (Thm. 5.2(b, b′))' with no credit. In the same column the conjunction cell does credit: '(Thm. B.5; convergence: Liu & Zuazua, 2026)'; the hard-shared guidance cell also credits Liu & Zuazua. A.2 (p.19) reads 'Theorem 5.2(b) shows that under hard conditioning at an identifying label every trajectory of the exact flow ends at that training example, for every w ≥ 0', again with no credit. §1 (p.2) says 'The closest convergence results leave open which of the possible limits are reached (Liu & Zuazua, 2026, Section 7)'; §2 (p.3) says 'and leave open which limits are reached (their Section 7)'. Credit appears only in the appendix: the p.14 preamble ('Theorems 5.1 and 5.2, whose fixed-strength core follows from prior work'); p.22 ('for a fixed w > 0, Liu & Zuazua (2026, Theorem 2.5(ii) and Corollary 3.7) give the rate O(ε)'); and C.1 on p.37 ('the convergence of every trajectory to the labelled atom in Theorem 5.2(b) also follows from their Theorem 2.5 and Corollary 3.7'). In mitigation, Contribution 3 (p.2) does not list 5.2(b) among the new results.
- Substantive: Correct. I read arXiv:2605.12231v2. Its Cor. 3.7 says: 'Assume that A1 ⊆ A2 are compact and λ > 1 ... For finite atomic laws, the endpoints belong to A1 ∪ S1 for every deterministic initialization'; Thm 2.5(i) gives convergence of every trajectory. Here A1 = {a_i}, A2 is all atoms with uniform weights, and λ = 1 + w > 1. The Voronoi skeleton S1 of a single atom is empty, so after the change of variables of C.1 every trajectory ends at a_i. Their Section 7(iv) says that equilibrium geometry does not determine reachability in general, so §1 and §2 describe L&Z faithfully in general. In this singleton nested case, however, the limit is decided. What 5.2(b) adds is the explicit bound (27) and part (b′), which p.22 itself implies.
- Smallest fix if it stands: After Thm 5.2 (p.5) and in the Table 1 cell 'the identified atom (Thm. 5.2(b, b′))', add: 'for fixed w > 0, (b) also follows from Liu & Zuazua (2026, Thm 2.5, Cor. 3.7) via App. C.1; new are the explicit bound and (b′)'. Add the same clause to the A.2 sentence on Thm 5.2(b). Optionally, in §1 and §2 add 'except in nested cases such as a single target atom (their Cor. 3.7)'.

### W2 (minor) — Table 1, p.3: hard shared-label column (mixture and two-field rows) and hard identifying-label column (three-or-more row); Eq. (5), p.5

**Finding.** A two-class average with c in (0,1) is Theorem B.7 at K = 2 and w = 0. By B.7(b), weighted centres that lie in their cells carry positive mass; numerically, with classes {0,10} and {4} and λ = (0.3, 0.7), every source ends at 2.8 or 5.8. Yet the two-field shared cell says 'which carry mass open', and the mixture cell mentions only ties. The identifying three-field cell is marked '–' although the identity behind (5) settles combinations of identifying fields; (5) is stated for λ ≥ 0 although it holds for signed weights.

**Seat's quote.** "finitely many endpoints (Liu & Zuazua, 2026); which carry mass open"

**Seat's proposed fix.** Two-field shared cell: 'for c in (0,1), weighted centres in their cells and two-class ties carry mass (Thm. B.7(b,c) at w = 0); otherwise open'. Add weighted centres to the mixture cell. Split the identifying three-field cell ('identifying fields only: that combination of atoms, every source'). State (5) for real weights summing to one.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Confirmed; Table 1 (p.3) checked against the rendered page.
- Hard-shared two-field cell: 'finitely many endpoints (Liu & Zuazua, 2026); which carry mass open'.
- Hard-shared mixture cell: 'class-label averaging (w = 0 below) charges a two-class tie (Thm. B.7(c))'. It mentions ties only.
- Hard-identifying 'Three or more fields' cell: '–'. The caption defines '–' as 'not covered by this paper or the cited results'.
- Hard-identifying two-field cell: 'of two identifying fields: that combination of their atoms, every source'. This needs signed weights and has no citation.
- Eq. (5) on p.5 is stated 'for fixed weights λi ≥ 0 summing to one'.
- C.1 (p.37) repeats the understatement: 'which of them are reached, and with what probability, we do not decide'.
- Thm B.7(b) (p.32), valid for every w ≥ 0, gives Pr(X1 = v_J) > 0 whenever v_J ∈ Ω_J. The remark on p.33 already shows a class average with no endpoint at a training example.
- Substantive: Correct. At w = 0, (22) is λ1 v_p1 + λ2 v_p2, so by B.7(b) a weighted centre λ1 a + λ2 b that lies in its cell has positive mass. I integrated the exact flow (Radau, rtol 1e-10, τ = 14) for classes {0,10} and {4} with λ = (0.3, 0.7). All 21 sources in [−6, 14] end at 2.8 or 5.8, and none at an atom. Both centres lie in their cells, with 4 as the unique nearest atom. Under N(0,1) the masses are about 0.64 and 0.36. Identity (5) holds for any real weights summing to one, so any constant-coefficient combination of identifying fields alone sends every source to Σ c_k a_k. One caveat for the fix: B.7 covers two class fields only. A class field mixed with the unconditional field at c ∈ (0,1) is not analysed (remark after B.5), so the new cell must say 'two class fields'. With the unconditional field included, the three-field identifying case beyond B.5 stays '–'.
- Smallest fix if it stands: In Table 1, hard-shared column:
- Two-field cell: 'two class fields, c ∈ (0,1): weighted centres in their cells and two-class ties carry mass (Thm. B.7(b,c), w = 0); otherwise which carry mass open'.
- Mixture cell: add 'and weighted centres in their cells (Thm. B.7(b))'.
Hard-identifying three-field cell: 'identifying fields only: that combination of their atoms, every source (5); with the unconditional field: –'.
State (5) for real weights summing to one, and qualify the matching C.1 sentence.

### W3 (minor) — Contribution 3, p.2; Theorem 5.2(c); App. C.1, p.37; App. C.5

**Finding.** 'With jumps' is claimed as a margin over prior work, but a schedule that is constant near the endpoint reduces to fixed strength, whatever its earlier jumps. The bi-Lipschitz flow map to the last switch (the paper's own C.5 argument) plus the C.1 deduction covers it; this includes guidance withheld up to a fixed time and interval guidance. By C.1's own account, the real margin is slow approach (deviation not square-integrable in log time) and possibly jumps that accumulate at the endpoint.

**Seat's quote.** "nonnegative schedules of bounded variation with jumps or slow approach"

**Seat's proposed fix.** State the margin as slow approach and jumps arbitrarily close to the endpoint. In A.1 or the Impact Statement, say that schedules constant near the endpoint follow from the fixed-strength case and the flow map.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Confirmed.
- Contribution 3 (p.2): 'new are positive mixtures, not fields of a mixed prior, and nonnegative schedules of bounded variation with jumps or slow approach (Thm. 5.2(c))'.
- C.1 (p.37) says the L&Z perturbation estimate 'covers, for example, schedules that are constant near the endpoint', and then that Thm 5.2(c) covers schedules 'including schedules with jumps and arbitrarily slow approach'.
- C.5 (p.48, 'Guidance that starts at a time t0'): the flow map to t0 is bi-Lipschitz and the law at t0 is absolutely continuous.
- A.1 (p.17) treats Jain et al. with 'from t0 the schedule is one of Theorem 5.2(c)'.
- The Impact Statement (p.9) relies on 'nonnegative guidance withheld up to a fixed time'.
- Kynkäänniemi et al. are cited on p.1 and p.22.
No passage says that schedules constant near the endpoint already follow from the fixed-strength case.
- Substantive: Correct. The fixed-strength deduction in C.1 shows that the fixed-w flow started at any heat time T has a Lebesgue-null exceptional set, because H_T/Z_T > 0 everywhere. So any absolutely continuous law at the last switch t1 ends on atoms almost surely. On [0, t1] a bounded measurable schedule gives a field that is Lipschitz in x, so the flow map is bi-Lipschitz and preserves null sets. Hence schedules constant on [t1, 1) reduce to fixed strength, whatever their earlier jumps. This covers guidance withheld up to t0 (Jain et al.). It also covers interval guidance: Kynkäänniemi et al. (arXiv:2404.07724, abstract) find guidance 'largely unnecessary toward the end (low noise levels)', so w = 0 near the endpoint. The real margin is a bounded-variation deviation that is not square-integrable in log time, e.g. w∞ + τ^(−1/2) (L&Z Prop. 3.1 needs r ∈ L²). Possibly jumps accumulating at t = 1 are also a margin, since Jiang & Ma Thm 4.3 covers only absolutely continuous schedules.
- Smallest fix if it stands: In Contribution 3 and at the end of C.1, replace 'with jumps or slow approach' by 'with slow approach to the limiting strength (deviation not square-integrable in log time) or jumps accumulating at the endpoint'. Add one sentence in A.1 or C.1: schedules constant near the endpoint, such as guidance withheld up to a fixed time or interval guidance, already follow from the fixed-strength deduction of C.1 with the bi-Lipschitz flow map of C.5.

### W4 (minor) — App. A.2 Composition, p.19; §5.5, p.7

**Finding.** Bradley et al. (2025, Def. 5.2 and Thm. 5.3) show that the fixed linear composition score is the exact score of the noised composition of factorised laws, so the deterministic flow samples it too. Atomic laws qualify: δ(0,0), δ(1,0) and δ(0,1) give (1,1) from every source. So 'not aware of an analysis' and the 'fixed guidance' contrast overstate novelty, which holds for generic finite data with ties.

**Seat's quote.** "exact empirical field, and we are not aware of an analysis of that question."

**Seat's proposed fix.** In A.2, credit Bradley et al. (2025, Thm 5.3) for identifying where a fixed linear composition ends when laws factorise, atomic laws included, and claim novelty for generic finite data. On p.7, contrast factorised laws with ties of generic data, not purpose with fixed guidance.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Confirmed. A.2 (p.19) reads: 'Bradley et al. (2025) characterise when linear score composition achieves a meaningful projective composition ... These works ask whether composition samples the intended law. We ask where it ends on the exact empirical field, and we are not aware of an analysis of that question.' §5.5 (p.7) reads: 'Projective composition (Bradley et al., 2025) aims at off-support combinations on purpose; ours arise from fixed guidance on finite data.' The paper never mentions their Def. 5.2 or Thm 5.3.
- Substantive: Correct. I read arXiv:2502.04549v3. By Def. 5.2 (Factorized Conditionals) and Thm 5.3, the compositional score ∇log p_b + Σ(∇log p_i − ∇log p_b) of the noised laws samples p̂ = p_b(x|M_b) Π p_i(x|M_i). The proof sketch rests on C[p⃗_t] = N_t[C[p⃗]]. So the composed score is the exact score of the noised p̂, and the probability-flow ODE also ends with law p̂.

The atoms δ(0,0), δ(1,0), δ(0,1) satisfy Def. 5.2 with M1 = {1}, M2 = {2}. Then v1 + v2 − vb = ((1,1) − x)/ε, and every source ends at (1,1); I checked this numerically. This example is identity (5) with signed weights.

A multi-atom factorised case also exists. Take three hard class fields: background U{(0,0),(0,1)}, classes U{(1,0),(1,1)} and δ(0,5). Every source ends at (1,5) (checked numerically). That case lies in Table 1's hard-shared 'three or more fields' cell, which is marked '–' ('not covered by ... the cited results').

Bradley et al.'s coefficients (1, …, 1, 1−k) equal the paper's conjunction at w = K − 1, so 'fixed guidance' does not separate the two works. For generic finite data factorisation fails, so the novelty at ties stands.
- Smallest fix if it stands: In A.2 replace the last sentence with: 'Bradley et al. (2025, Def. 5.2, Thm 5.3) identify the law a fixed linear composition samples when the laws factorise over coordinate blocks, which finite atomic laws can do; for generic finite data this fails, and we are not aware of an analysis of where the composition ends.' On p.7, contrast factorised laws with ties of generic finite data instead of using 'fixed guidance'.

### W5 (minor) — Impact Statement, p.9; App. A.1, p.17; §2 and App. A.2 Guidance

**Finding.** The Impact remark that stronger guidance concentrates the endpoint law cites only trained-model and Bayes-optimal work. Two works the paper already cites give closer evidence. Jiang & Ma (2026, v2, Sec. 6.1, Table 1) work in the same positive-prior finite-atom setting: their min–max ratio of favoured atoms falls from 0.665 to 0.099 as guidance grows. Chidambaram et al. (2024, Thm 1) prove edge concentration with probability 1 − e^{−Ω(w)}. The paper cites both only negatively.

**Seat's quote.** "In our computed examples stronger guidance concentrates"

**Seat's proposed fix.** Cite Jiang & Ma (Sec. 6.1, Table 1) as numerical evidence at a positive cutoff, and Chidambaram et al. (Thms 1–2) with Wu et al. (2024) as proved concentration in continuous settings. In A.2, state the positive content of Chidambaram et al.

**Check (textual and merits): partly_confirmed**, severity overstated, confidence high.

- Textual: Mostly confirmed. The Impact Statement (p.9) reads: 'In our computed examples stronger guidance concentrates the endpoint law on fewer records (Figure 1(a,b)), which we have not proved in general; ... consistent with reports ... (Jain et al., 2025) and with the Bayes-optimal analysis of Kim et al. (2026)'. Neither Jiang & Ma §6.1 nor Chidambaram et al. Thm 1 is cited there or in A.1. Chidambaram et al. are cited only for 'Guidance does not sample the guided target law' (§2, p.3; A.2, p.18, 'Theorems 1–2').

Two parts of the finding do not hold. First, 'cites both only negatively' is wrong for Jiang & Ma: their Thm 4.2 and 4.3 density formulas are cited and used positively (§2, A.2, C.1 on pp.36–37, Table 8). Second, Wu et al. (2024) are already credited in A.2 (p.19) with the positive result that guidance 'raises classification confidence and lowers the differential entropy'.
- Substantive: The cited content is accurate. Jiang & Ma (arXiv:2607.19725v2, §6.1) use ten point masses on a circle with a conditional that reweights the same support by [2,2,2,2,1,…]. They run constant CFG at ω̄ ∈ {3,5,7,9} with 50-step DDIM, nearest-point assignment and t0 = 0.001. Their Table 1 Min-Max-ratio falls 0.665, 0.368, 0.193, 0.099, and the text says constant CFG 'nearly extinguishes the peripheral preferred modes'. This is the same positive-prior, finite-atom setting, at a positive cutoff. Chidambaram et al. (arXiv:2409.13074, Thm 1; formal Thm 4) treat disjoint intervals with exact scores and the probability-flow ODE: the sample lands in [α2(1 − O(1/√ln w)), α2] with probability 1 − e^(−Ω(w)). Both are closer to the exact field than the works the remark cites. The remark itself is explicitly hedged and claims no novelty.
- Smallest fix if it stands: At the Impact remark, or in A.1, add: 'as Jiang & Ma (2026, Sec. 6.1, Table 1) observe numerically at a positive cutoff for point masses with a reweighted conditional, and as Chidambaram et al. (2024, Thm 1) and Wu et al. (2024) prove in continuous settings'. Optionally add the positive content of Chidambaram et al. in A.2.

### W6 (minor) — §2 Guidance and composition, p.3

**Finding.** §2 groups Garipov et al. (2023), who compose through classifier guidance with state-dependent posteriors (as A.2 says), under the constant-coefficient score-sum conjunction. Its product-of-experts clause ('whose exact field ends on an atom') omits the positive-prior qualifier: under hard conditioning the supports are disjoint and the product target vanishes, so the B.5 and B.7 blends belong to the score sum alone.

**Seat's quote.** "2022; Garipov et al., 2023); our blends belong to this"

**Seat's proposed fix.** Cite Liu et al. (2022) alone for the score sum and move Garipov et al. to the state-dependent operators. Add 'with strictly positive priors' and a clause that under hard conditioning the product vanishes.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Confirmed. §2 (p.3, page rendered) reads: 'Compositional generation adds guidance terms (Liu et al., 2022; Garipov et al., 2023); our blends belong to this score-sum conjunction, not to the product of experts it does not sample (Du et al., 2023), whose exact field ends on an atom (Appendix A.2).' A.2 (p.19) supplies both missing pieces: 'Over strictly positive priors on the atoms this product target is again a strictly positive prior, whose exact field ends on an atom almost surely (Theorem 5.1)' and 'Garipov et al. (2023) compose ... through classifier guidance'. The main-text sentence drops the positive-prior qualifier and the 'almost surely', and it groups Garipov et al. with the constant-coefficient score sum.
- Substantive: Correct. Garipov et al. (arXiv:2309.16115v1, Prop. 5.4, Thm 5.5, Eqs. (26)–(28)) sample from a mixture whose weights depend on the state, p(y=i|x_t) = ω_i p_{i,t}/Σ_j ω_j p_{j,t}, plus a learned guidance term ∇log p̃(y1..yn|x_t). That is not a constant-coefficient score sum. Under hard conditioning, δ_a·δ_b = 0 for distinct identifying labels, and distinct classes have disjoint supports. So the product target is the zero measure and has no field, and the blends of Thms B.5 and B.7 belong to the score sum alone.
- Smallest fix if it stands: In §2, cite Liu et al. (2022) alone for the score-sum conjunction and describe Garipov et al. as composition through state-dependent classifier guidance. Then write '...not to the product of experts it does not sample (Du et al., 2023), which with strictly positive priors ends on an atom a.s. and which vanishes under hard conditioning (disjoint supports)'.

### W7 (minor) — Impact Statement, p.9; §5.5 / Table 6

**Finding.** The body correctly says that negative prompting by substitution only reweights with positive priors (Thm 5.2, Tables 1 and 6), and that only the unconditional-base recipe blends (Prop 5.7). The Impact Statement drops the 'on an unconditional base' qualifier, and the paper never says that deployed samplers use substitution: Ban et al. (2024, Eq. (5)), cited only empirically, write (1+w)ε(p+) − wε(p−) for Stable Diffusion via diffusers.

**Seat's quote.** "such as the conjunction of conditions or a negative prompt within an interval of scales"

**Seat's proposed fix.** In the Impact Statement, write 'a negative prompt on an unconditional base within an interval of scales'. In §5.5 or the Table 6 caption, note that common samplers use substitution (Ban et al., 2024, Eq. (5)), which Theorem 5.2 covers.

**Check (textual and merits): partly_confirmed**, severity fair, confidence high.

- Textual: The Impact Statement (p.9) says: "the blends reached by signed combinations of three or more fields, such as the conjunction of conditions or a negative prompt within an interval of scales, are combinations of training records". The words "on an unconditional base" are indeed missing. But the sentence's own qualifier, "signed combinations of three or more fields", already rules out the two-field substitution recipe, so the qualifier is implicit rather than dropped. The body treats both recipes. Contribution 1 (p.2): "a negative prompt on an unconditional base qualifies only for a bounded interval of negative scales (Sec. 5.5)". §5.2 (p.5): "so are guidance towards one condition with another as base and negative prompting by substitution, vneg + s (vpos − vneg)". Table 1 (p.3): "Any fixed affine combination of two fields, e.g. negative prompt by substitution: atoms, a.s. (Thm. 5.2(a))". Table 6, first row (p.24): "no, probability 0 (Thm. 5.2)". The finding is right that no passage says which recipe deployed samplers use: searches for deployed, default and diffusers find nothing. Ban et al. appear only as "studied empirically" (A.2, p.19; Table 6 caption, p.24).
- Substantive: I read Ban et al. (arXiv:2406.02965v1). Their Eq. (5) is "(1 + w)ε(x_t, c(p+), t) − wε(x_t, c(p−), t)", which they obtain "when the empty string ∅ in the unconditional error is replaced by an actual prompt". They run it on "Stable Diffusion v2 ... provided by diffusers". In the paper's notation this is v_neg + (1+w)(v_pos − v_neg), a two-field affine combination, so with positive priors it falls under Thm 5.2(a). The citation is accurate. Caveat on 'Why it matters' ('the paper shows blending only for the other recipe'): Table 1's hard-identifying cell ("of two identifying fields: that combination of their atoms, every source") sends substitution with s > 1 to s·a_pos + (1−s)·a_neg. That point is off the atoms and carries full mass, which is a blend by the paper's own definition. Under hard shared labels Table 1 leaves the substitution recipe open. So a note on the deployed recipe must say that Thm 5.2 covers it only with positive priors. As written, the Impact Statement is accurate; the change is a clarity gain for practitioners.
- Smallest fix if it stands: Impact Statement (p.9): write "a negative prompt on an unconditional base within an interval of scales". In §5.5 or the Table 6 caption, add: "Common samplers implement negative prompts by substitution (Ban et al., 2024, Eq. (5)); with positive priors this two-field recipe only reweights (Thm. 5.2(a)); for hard labels see Table 1."

### W8 (minor) — §2, p.3; App. A.2 Guidance and Composition, pp.18–19 (absence)

**Finding.** Two related works are missing. LogDiff (Alesiani et al., 2026, arXiv:2602.05549) gives conditional independence as a sufficient condition for exact logical (conjunction) guidance; this bears on when (11) samples its target and on the blends at ties. Signed Rectified Flow (Liao et al., 2026, arXiv:2607.18516) generates from a signed combination of laws and is used against memorisation, a foil for 'mixture of fields is not the field of a mixed prior'. Judging from their abstracts, neither threatens novelty.

**Seat's quote.** "Compositional generation adds the guidance terms of several conditions (Liu et al., 2022)."

**Seat's proposed fix.** Cite LogDiff in A.2 Composition, with a sentence on whether (11) meets its condition at a tie. Cite Signed Rectified Flow in A.2 Guidance, as an intervention on laws rather than fields that Theorems 5.1–5.4 do not cover.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Neither work is cited. A full-text search of manuscript.txt and main_conf.tex for Alesiani, Liao, LogDiff, "Signed Rectified", "logical guid" and "conditional independence" returns only an unrelated proof line. A.2 Composition (p.19) cites Liu et al. 2022, Du et al. 2023, Skreta et al. 2025a/b, Garipov et al., Bradley et al. 2025 and Miglior et al. 2026, and ends: "These works ask whether composition samples the intended law. We ask where it ends on the exact empirical field". A.2 Guidance (p.19) covers Chen et al. 2024, Ban et al., Perp-Neg and Koulischer et al. The evidence quote is verbatim at p.19 (and p.1).
- Substantive: arXiv:2602.05549 (v1 5 Feb 2026, v2 23 Mar 2026; Alesiani, Warrell, Bien, Christiansen, Ferraz, Niepert). Its Prop. 3.1 makes logical guidance exact when every ∧-node satisfies p_t(ψ∧χ|x) = p_t(ψ|x)p_t(χ|x) for all t and x, that is, conditional independence given X_t. The conjunction score is then the Liu et al. score sum, which is (11) at w = K−1. In the paper's setting, two noisy labels of one record are independent given the record but not given x_t, and least so at a tie. This fits A.2's statement that the conjunction does not sample its product target, so the suggested sentence is apt. arXiv:2607.18516 (v1 20 Jul 2026, v2 8 Nov 2026; Liao, Su, Chen, Liu). Its Eq. (3), v = [(1+α)π⁺v⁺ − απ⁻v⁻]/[(1+α)π⁺ − απ⁻], is the field of a signed mixture of laws, with posterior weights linear in the signed prior. It is implemented as state-dependent guidance (Eq. (5)). Its anti-memorisation section uses the closed-form empirical FM field (its Eq. (7)) as the negative branch. It is a fair foil for "a field mixture is not the field of a mixed prior". Its theory (Prop. B.3, Thm. B.4) concerns t < 1, and neither paper analyses endpoint laws of fixed-coefficient combinations on finite data, so neither threatens novelty.
- Smallest fix if it stands: A.2 Composition: cite Alesiani et al. (2026, Prop. 3.1), under which the score-sum conjunction is exact when the conditions are independent given x_t. Add that two noisy labels of one record are independent given the record but not given x_t, and least so at a tie. A.2 Guidance: cite Liao et al. (2026), which targets the field of a signed mixture of laws, uses state-dependent weights and the exact empirical field as its negative branch, and is not covered by Theorems 5.1–5.4.

### W9 (minor) — App. A.2 Memorisation, p.18; Table 8, p.37 (absence)

**Finding.** Baptista et al. (2025, Thm 4.3, arXiv v2) prove that limit points of the exact empirical PF-ODE (VE/VP) are training points (at rate σ(t)) or lie on the Voronoi boundary, and conjecture that the boundary case has probability zero. This is the single-field precursor of the candidate sets C ⊆ C′. The paper cites the work only for Def 6.2, Thm 6.4 and Ex 4.4, and Table 8 omits Thm 4.3.

**Seat's quote.** "Definition 6.2 and Theorem 6.4) give the empirical law on the samples sharing an observed label"

**Seat's proposed fix.** Add Thm 4.3 to A.2 and a row to Table 8, with a sentence on how C sharpens the Voronoi alternative. Note that Wan et al. (2025, Thm 5.3), via the App. C.1 change of variables, settle the conjecture.

**Check (textual and merits): partly_confirmed**, severity overstated, confidence high.

- Textual: Baptista et al. are cited at §3, p.4 ("cf. Baptista et al., 2025"), A.2, p.18 ("Definition 6.2 and Theorem 6.4) give the empirical law on the samples sharing an observed label"), Fact A.1 ("cf. ... Theorem 6.4"), Example A.3, p.22 ("Baptista et al. (2025, Example 4.4) give this example for the variance-exploding probability-flow ODE") and Table 8, p.37 ("Def. 6.2, Thm. 6.4"). Theorem 4.3 is never cited, and Table 8 omits it, as the finding says. However, Table 8 and A.2 already credit stronger single-field results: Wan et al. (2025, Thm 5.3), "Almost every trajectory has a limit. Its law is the prescribed data law, including for finite data"; Liu & Zuazua (2025, Thm 3.7); and Liu & Zuazua (2026, Thm 2.5), whose nearest-support equilibria are "for a mixture ... the critical points of a distance potential".
- Substantive: I read Baptista et al. v2 (18 Mar 2025). Their Thm 4.3, for VE and VP: "Any limit point x⋆ ... is either in V^r or on ∂V^r. If x⋆ ∈ V^r, then it is one of the data points ... |x(t) − x⋆| ≲ σ(t)". In §4.2 they "conjecture that with probability one with respect to x_T drawn from a Gaussian, the limit points are the data points". The finding describes both accurately. The conjecture is settled as the finding says: Wan et al. Thm 5.3 gives (Ψ1)#p_prior = p with almost-everywhere limits, and the App. C.1 change of variables plus the finite-time diffeomorphism argument carries this over. The framing 'single-field precursor of C ⊆ C′' is overstated. The finite candidate set C (points in the convex hull of their nearest atoms, i.e. critical points of the distance to the atoms) corresponds to Liu & Zuazua's nearest-support equilibria, which the paper credits. Thm 4.3's alternative, the whole Voronoi boundary, is weaker, and Wan et al. themselves call Baptista et al. concurrent. The omission is a small credit gap, not a positioning error.
- Smallest fix if it stands: Add one clause to A.2 Memorisation (p.18): "Baptista et al. (2025, Theorem 4.3) show that limit points of the exact VE/VP probability-flow ODE are training points or lie on Voronoi boundaries, and conjecture that the latter has probability zero; this follows from Wan et al. (2025, Theorem 5.3) through App. C.1." A Table 8 row is optional.

### W10 (minor) — Title and Abstract, p.1; §5, p.4; Table 3, p.14

**Finding.** In conditional flow matching (Lipman et al., 2023), 'conditional' names the per-sample path given the data endpoint, which ends at its own example by construction. The paper means the label-conditional minimiser, and also calls v_p 'the conditional velocity of the coupling'. Table 3 does not flag the clash, so the title question can be misread as trivial.

**Seat's quote.** "the exact conditional flow-matching field, the regression target that a network is fitted to"

**Seat's proposed fix.** Say 'label-conditional' in the abstract and §3, contrast it with the per-sample conditional field, and add a Table 3 entry.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: The title: "Which Interventions Keep the Exact Conditional Flow on Its Training Set?". Abstract, p.1: "the exact conditional flow-matching field, the regression target that a network is fitted to". §3, p.4: "with target U = X1 − X0", so the paper itself also calls the per-sample velocity the target. §5, p.4: "let vp be the conditional velocity of the coupling I ∼ p, X1 = aI". Impact Statement, p.9: "the exact field of conditional flow matching". Table 3, p.14: "exact conditional and unconditional minimisers of (2)"; its 'Terms and their usual names' section has no entry for 'conditional'. "label-conditional" appears nowhere.
- Substantive: Lipman et al. (arXiv:2210.02747v2, §3) define a "conditional probability path p_t(x|x1)", a "conditional vector field u_t(·|x1)", a "marginal vector field" and the "Conditional Flow Matching (CFM) objective". There, 'conditional' means given the data sample, and the CFM minimiser is the marginal field. So what the paper calls a 'conditional velocity' (v_p) is Lipman's marginal field, and the clash is real. Two things mitigate it. The next sentences of the abstract (label noise, hard conditioning, classifier-free guidance) and §3 fix the label sense, and 'conditional flow matching' is also used in the literature for label- or observation-conditional models (e.g. the cited Dasgupta et al., 2026). The 'misread as trivial' risk therefore comes mainly from the title. The fix is a few words.
- Smallest fix if it stands: Write "label-conditional" once in the abstract and in §3. Add a Table 3 entry: "conditional: on the label; not the per-sample conditional field u_t(x|x1) of conditional flow matching (Lipman et al., 2023), whose flow ends at its own sample". On p.4 write "the velocity (posterior-mean) field of the coupling" in place of "the conditional velocity of the coupling".

### W11 (minor) — App. A.1, p.16; App. C.1; Impact Statement, p.9

**Finding.** The latent-diffusion bridge assumes one fixed latent code per training image. LDM uses a KL-regularised encoder with a Gaussian posterior (Rombach et al., 2022). If training samples that posterior or uses flips or crops, the exact target is a smoothed law (the Prop. E.1 regime), not finitely many atoms. The conclusion about Somepalli et al. and Jain et al. then holds only up to the posterior spread. Whether the cited pipelines sample the posterior is [UNVERIFIED].

**Seat's quote.** "the atoms are then latent codes of training images, not the images"

**Seat's proposed fix.** State the assumption of a deterministic encoding (e.g. the posterior mean) and no augmentation. Otherwise the target is smoothed as in Prop. E.1 and the conclusion holds up to the posterior spread. Cite Rombach et al. (2022).

**Check (textual and merits): partly_confirmed**, severity fair, confidence medium.

- Textual: A.1, p.16: "The bridge covers the exact fields of the latent training codes and deterministic integrators of that ODE; the atoms are then latent codes of training images, not the images". App. C.1, p.36: "a deterministic integrator of it integrates the heat-flow ODE of the law of the latent codes". Impact Statement, p.9: "for the latent codes of the training images and for deterministic samplers". Nowhere does the paper mention the autoencoder's posterior, KL regularisation or augmentation, and Rombach et al. are not cited. One fixed code per image is assumed silently.
- Substantive: This is confirmed for the model class. Rombach et al. (arXiv:2112.10752v2, App. G): "For a KL-regularized latent space, we sample z = E_μ(x) + E_σ(x)·ε =: E(x), where ε ∼ N(0, 1)" (KL weight about 1e-6). The latent training law is then a Gaussian mixture around the codes. Its exact field is that of a smoothed law, an anisotropic analogue of Prop. E.1, with absolutely continuous endpoints, so the A.1 conclusion holds only up to the posterior spread, which may be tiny. Somepalli et al. 2023a (arXiv:2305.20086) fine-tune SD v2.1 with the autoencoder frozen "as in the original training run". Neither they nor Jain et al. (arXiv:2411.16738v2) say whether latents are sampled, so the pipeline-specific point remains [UNVERIFIED]. The finding has one error: flips or crops do not smooth the law. They add finitely many augmented codes as atoms, so endpoints are augmented copies.
- Smallest fix if it stands: Add one sentence to A.1/C.1: "The bridge assumes one fixed latent code per training image, e.g. the encoder's posterior mean, and no augmentation; latent diffusion as published samples z = E_μ(x) + E_σ(x)ε during training (Rombach et al., 2022, App. G), so the target is a Gaussian smoothing of the codes as in Prop. E.1 and the conclusion about Somepalli et al. and Jain et al. holds up to the posterior spread; flips or crops add augmented codes as atoms."

### W12 (minor) — Abstract, p.1; Theorem 5.1, §5.1; App. A.2 Label noise and kernel readings, p.18

**Finding.** Theorem 5.1 needs time-independent priors, and positivity alone is not enough. The smoothed score of Scarvelis et al. (2025, Eqs. (3)–(4), arXiv v3) is, at each time, a uniform positive mixture of exact scores with priors ∝ exp(σt⟨ε_m, x_i⟩/(1−t)²). These priors are positive but their log-odds diverge, and its samples converge to off-data barycentres (their Thm 5.1). A.2's contrast that they 'change a single field' hides this.

**Seat's quote.** "They change a single field; our blends come from a signed combination of exact fields."

**Seat's proposed fix.** Say 'time-independent' priors in the abstract and at Theorem 5.1. In A.2, describe Scarvelis et al.'s field as a positive mixture with time-dependent priors, which Theorem 5.1 excludes.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Abstract, p.1: "When the priors are strictly positive on a common finite support ... positive mixtures of fields ... only reweight" and "Among combinations with constant coefficients, leaving the training set needs three or more fields, some subtracted". Neither sentence has a time-independence qualifier, and §1 likewise defines a positive prior only as "strictly positive on the same finite support". Theorem 5.1, p.4: "For a probability measure Π on P+_N, every trajectory of the field mixture vΠ = ∫ vp Π(dp)", where time independence is only implicit. A.2, p.18: "They change a single field; our blends come from a signed combination of exact fields." One mitigation the finding omits: §2 (p.3) and the Table 1 caption put score smoothing out of scope, but for the stated reason "changing the field itself", not time dependence.
- Substantive: I read Scarvelis et al. v3 (5 May 2025). Eq. (3) averages k_t(z + σε_m) and leaves −z unperturbed ("We do not add noise to the −z term"). Eq. (4) gives weights softmax(−(‖z − tx_i‖² + σt u_{i,m})/(2(1−t)²)) with u_{i,m} = −2⟨ε_m, x_i⟩. Their velocity (6) is therefore (1/M)Σ_m v_{p_m(t)}, a uniform positive mixture of the paper's exact fields with priors p_{m,i}(t) ∝ exp(σt⟨ε_m, x_i⟩/(1−t)²). These priors are strictly positive, but their log-odds grow like t/(1−t)². I checked the identity numerically (max relative difference 1.4e-13). I also integrated a 1-D case (atoms ±1, M = 2, ε = ±1, σ = 0.5): sources in about (−0.70, 0.70), Gaussian mass about 0.52, end at the midpoint 0. Their Thm 5.1 (Euler sampler, step → 0) gives barycentres of M-tuples. So positivity at each time is not enough, and two equally weighted positive fields leave the training set. Theorem 5.1 is correct as stated, with Π fixed, but the abstract's mixture and sign-rule sentences need the qualifier.
- Smallest fix if it stands: Abstract: "When the priors are fixed in time and strictly positive on a common finite support". Theorem 5.1 (main text and App. A.3): "Π a probability measure on P+_N not depending on t". A.2, p.18: replace "They change a single field" with "Their smoothed field is a uniform positive mixture of exact fields whose priors, ∝ exp(σt⟨ε_m, x_i⟩/(1−t)²), depend on time with diverging log-odds, which Theorem 5.1 excludes".

## Reviewer 3 (perspective)

### W1 (minor) — Sec. 7, p. 8 (main text), with the definitions only in Table 9 and App. F.1, pp. 74-75

**Finding.** Sec. 7 is the only main-text report of the trained-network replication results. It says 0.168/0.276 of the samples 'fail the ratio test', 'which all exact-field samples pass', and that 'most still copy one image' under SSCD and the Carlini criterion. Pages 1-9 never give the thresholds (1/3 ratio; SSCD 0.5/0.608; delta 1.273/0.899) or their held-out false-positive rates (about 5%/1% and 1%/0.1%). They also never give the test's polarity: passing means flagged as a copy, which privacy readers will likely invert. They omit the F.1 scope limit that the SSCD half of the claim fails at the 0.1% threshold (0.874).

**Seat's quote.** "exact-field samples pass; most still copy one image under"

**Seat's proposed fix.** Add one parenthesis to Sec. 7 giving the polarity, the thresholds with their held-out false-positive rates, and the fact that the SSCD statement fails at the 0.1% threshold. Optionally move the Leak, Exposure and Ratio test rows of Table 9 into the Sec. 3 'Terms' paragraph.

**Check (textual and merits): partly_confirmed**, severity fair, confidence high.

- Textual: Confirmed core. Sec. 7, p. 8 is the only main-text report of trained-network replication: "On CIFAR-10, 0.168 (h = 4) and 0.276 (h = 6) of their samples fail the ratio test of Yoon et al. (2023), which all exact-field samples pass; most still copy one image under self-supervised copy detection (Pizzi et al., 2022) and the criterion of Carlini et al. (2023, Section 5.1) (Table 9)." A search of pp. 1-9 finds no cosine, quantile, held-out, 0.608, 1.273, 0.899, 0.874 or 1/3. The only threshold mention is Sec. 1, p. 2: "measured at a threshold (Table 9)". The values appear only in the appendix. Table 9, p. 74: ratio test "Passed if the nearest training image is at most 1/3 as far as the second nearest"; SSCD "c = 0.5 and c = 0.608 flag about 5% and 1% of held-out images". The Extraction row gives no delta value. F.1, p. 75: "delta = 1.273 flags 1% of them and delta = 0.899 flags 0.1%". The scope limit is in F.1 only, p. 75: the SSCD statement "holds for thresholds up to the 99% quantile ... at stricter thresholds it does not ... (at the 99.9% quantile, 0.874 ...)". Weaker sub-point: polarity is never defined in the main text, but context conveys it. P. 8 has "which all exact-field samples pass; most still copy", and p. 9 has "a midpoint fails the nearest-neighbour ratio test for copies, yet gives both records". So the claim that privacy readers "will likely invert" the test is speculative. P. 8 is full to its last line, so any addition needs an offsetting cut.
- Substantive: The F.1 numbers support the finding's reading. Among ratio-test failures, SSCD copy shares are 0.715/0.752 at c = 0.5 and only 0.560/0.571 at c = 0.608. The sweep reaches 0.22-0.24 at 0.8, so the shares are well below one half at 0.874. Extraction shares are 0.841/0.862 at delta = 1.273 and 0.584/0.566 at delta = 0.899. So 'most still copy' holds for both instruments up to 1% FPR, and at 0.1% only for the Carlini criterion, exactly as the finding says. A main-text claim that depends on a threshold should state its threshold and FPR. Sec. 7 has only a bare pointer to Table 9, and the caveat that a share 'holds at its threshold only' sits in the appendix caption.
- Smallest fix if it stands: In Sec. 7, change the end of the sentence to: "...most still copy one image under SSCD (Pizzi et al., 2022) and the criterion of Carlini et al. (2023, Section 5.1) at thresholds that flag 1% of held-out images, though the SSCD statement fails at 0.1% (Table 9)." Trim an equal amount elsewhere on p. 8. A gloss such as "(passing flags a copy)" is optional.

### W2 (minor) — Impact Statement, p. 9; Table 9 'Leak' row, p. 74; App. A.1 bullet 'Whether a blend leaks', pp. 17-18

**Finding.** The leak definition ('a point from which it can be reconstructed') names no adversary knowledge. The Impact Statement says odd-cycle midpoints give every record 'to an adversary who holds none'. That adversary must recognise exact midpoints, know the pairing (which requires the labels and h), issue composed queries above w_c, and see exact endpoints. In the inpainting design the labels are the top halves of the records, so 'holds none' still means holding half of every record. Reconstruction is defined relative to side information (informed adversary), so the strength of the claim cannot be judged as written.

**Seat's quote.** "records to an adversary who holds one of them, and midpoints along an odd cycle of pairs give every record on it"

**Seat's proposed fix.** Add a clause naming the access model to the Table 9 Leak row and to the Impact Statement sentence: the adversary holds the labels and h, chooses composed queries above w_c, observes exact outputs and knows the pairing. Relate it to informed-adversary reconstruction (Balle et al., 2022).

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Table 9 Leak row, p. 74: "The sampler returns a record, a copy of it, or a point from which it can be reconstructed." The Impact Statement, p. 9 has the same definition and then: "gives both records to an adversary who holds one of them, and midpoints along an odd cycle of pairs give every record on it to an adversary who holds none (Appendix A.1)." A.1, p. 18 names side information for the pair case only: "gives a_j = 2z - a_i to an adversary who holds a_i and knows the pairing". The odd-cycle sentence ("If the pairs whose midpoints are returned contain an odd cycle ...") assumes the pairing without stating it, and the Impact Statement drops "knows the pairing" altogether. Inpainting labels are top halves: F.1, p. 73 "the label of an image is its top half (k = 1536)"; A.1, p. 17 "with y^i the top half of a_i".
- Substantive: The identity is correct; on a triangle, m_ij + m_ik - m_jk = a_i. Without the pairing, any three returned points give three candidate 'records', so knowing the cycle structure is essential, and errors add up over the 2r+1 midpoints, so exact outputs matter. One requirement on the finding's list is overstated: h is not needed. At y = y^i the self-weight is always the largest weight (Gaussian kernel, distinct labels), so the labels alone say which record each composed condition favours. A large enough w exceeds w_c without knowing h; h only gives w_c's value. A further access assumption is unstated. Under the exact field, a composed query also returns a_i and a_j verbatim, so blends add harm only when verbatim outputs are withheld, for example by a copy filter that midpoints evade. Balle et al. (arXiv:2201.04845) do define reconstruction against an informed adversary "who knows all the training data points except one". The core point stands: the strength of the odd-cycle claim cannot be judged without the access model.
- Smallest fix if it stands: In the Impact Statement, change "to an adversary who holds none" to "to an adversary who holds none of them but knows which pair each exact midpoint averages (e.g. from the labels it composed)". In the Table 9 Leak row, add "by an adversary with the side information stated where the term is used". Optionally, note in A.1 that blends add harm over verbatim outputs when copies are filtered. Do not list h as required.

### W3 (minor) — App. F.1, pp. 73-75 (design, copy-detection check, extraction criterion, non-member controls); conclusions repeated in Sec. 7 p. 8, A.1 p. 16, A.4 p. 23

**Finding.** The label is the top half of a training image and the 48 query conditions are training labels. Yet the ratio test, the extraction criterion and SSCD are applied to the whole 3072-pixel sample. The null is unconditioned test images, none of which shares a half with any training image. A sample that reproduces the given half is close to its conditioning record in half its pixels and can be flagged as a copy. CutMix-trained SSCD variants are trained to match partial copies. The held-out false-positive rates do not cover this case. The paper reports neither the share of samples whose nearest image is the conditioning record nor any half-split analysis. Carlini et al. (2023, Sec. 5.3), whose adversary the design instantiates, use with/without-target models for this reason. 'Most still copy one image' may be overstated; the ratio-test failure fractions are unaffected.

**Seat's quote.** "are feature-space copies of a training image, against 0.999 and 1.000 of those that pass it."

**Seat's proposed fix.** Recompute the three criteria on the generated bottom half only, or calibrate the null on spliced images (training top half with a test bottom half), or report how often the nearest training image is the conditioning record. Until then, qualify 'most still copy one image' as possibly inflated by the supplied half.

**Check (textual and merits): partly_confirmed**, severity fair, confidence medium.

- Textual: The design facts hold. F.1, p. 73: the label is the top half and the samples are drawn "At 48 training conditions"; p. 74: "16 shared sources at each of the 48 conditions". All instruments are whole-image: the ratio test is "in pixels" (Table 9), extraction uses the "l2 distance to the nearest training image", and SSCD uses "32 x 32 images upsampled to 224". The null, p. 75: "The 10000 CIFAR-10 test images are in no training draw. Scored with the same instruments". Its only stated caveat concerns blur ("does not control for blur"), not the supplied half. Nowhere does the paper report the share whose nearest image is the conditioning record, or any half-split analysis; the SSCD checkpoint is not named. The claim recurs in Sec. 7 p. 8, A.1 p. 16 and A.4 p. 23.
- Substantive: Both citations check out. Carlini et al. (arXiv:2301.13188v1, Sec. 5.3) inpaint "using diffusion models that are trained with and without the images", and App. D concludes that the attack works "because of memorisation and not due to generalisation". Pizzi et al. (arXiv:2202.10261v1, Sec. 4.2) say that mixed-image augmentations, CutMix included, "model partial copies". So the confound is real in principle, and the unconditioned null cannot calibrate it. But the paper's own numbers limit it, contrary to the claim that its size cannot be determined. On p. 75, the failures' median nearest-image distance is 6.5/6.7 against 20.6-20.7 for test images, and below the least distance between two training images (g >= 7.24). So at least half of the failures lie within 6.7 of a training image in the generated half too, which a supplied half alone cannot produce. Extractions also cover 274-325 (h=4) and 422-460 (h=6) distinct images per network from 48 conditions, so many flags concern records other than the conditioning one. The extraction half of 'most' (0.841/0.862) looks robust. The fragile case is SSCD at 0.608 (0.560/0.571; Wilson lower bounds 0.511/0.532). The shared half makes passing the ratio test easier, so the failure fractions are conservative.
- Smallest fix if it stands: In F.1, add one sentence: the instruments are applied to whole images whose top half the query supplies, and the test-image null shares no half. The median failure is nevertheless within 6.5-6.7 of a training image, below the 7.24 between any two training images, so the supplied half cannot explain most extraction flags. Optionally, report from the stored samples the share of failures nearest their conditioning record and the bottom-half-only shares. Hedge the SSCD claim at 0.608.

### W4 (minor) — App. A.1, bullet 'Which record is returned is computable from the labels', p. 17

**Finding.** A.1 asserts that 'neither ranking transfers to our trained image networks'. The supporting evidence concerns second moments (variance slopes 0.32-0.43, A.4) and ratio-test failures, not per-record ranking. The paper never measures, at the 48 conditions y^i, how often a trained network returns the conditioning record or whether that rate tracks p_i(y^i). The Impact Statement's 'We have not shown' wording is the careful one; the A.1 sentence is a stronger, unmeasured negative claim. Its auditor clause is also ambiguous: it does not say whether the auditor lacks the labels or whether the ranking does not apply.

**Seat's quote.** "and neither ranking transfers to our trained image networks; an external auditor with black-box access cannot use it."

**Seat's proposed fix.** From the stored samples, report the self-return rate at each condition against p_i(y^i), with a rank correlation across the 48 conditions. Otherwise reword to 'we have not tested whether either ranking transfers', and say what the auditor lacks.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: A.1, p. 17: "Under guidance the support is the same, but the weights have no closed form, and neither ranking transfers to our trained image networks; an external auditor with black-box access cannot use it." The cited evidence is second moments (A.4, p. 23: "slopes from 0.32 to 0.43") and ratio-test failures. The Impact Statement, p. 9 is more careful: "We have not shown that this holds for trained image models". No self-return or per-record comparison appears anywhere. The image network was also never sampled under guidance. Sec. 8, p. 8: "the label-noise runs add one U-Net on CIFAR-10". Table 10 caption: "label-noise sampling only, not composed sampling". So the guidance half of 'neither' has no trained-image measurement at all.
- Substantive: The second-moment mismatch shows that the reference's exposure levels do not carry over. At h=4 the generated variance has median ratio 5.30 to the reference (Table 12), and 274-325 distinct images are extracted against a reference n_eff mean of 2.6. That says nothing about the ordering of records. The paper's own data in fact show partial tracking across conditions. At h=4 the slope is 0.36 [0.22, 0.51] over three draws, so the interval excludes 0, and R^2 is 0.785 on the original run. 'Does not transfer' is therefore stronger than the evidence, and partly in tension with it; what is shown is 'does not follow the reference'. The auditor clause is mildly ambiguous, as the finding says.
- Smallest fix if it stands: Replace the sentence with: "Under guidance the support is the same, but the weights have no closed form; we have not tested whether either ranking holds for trained networks, whose image samples do not follow the reference's second moments (Appendix A.4), so an auditor cannot read a trained model's exposure off the labels." Alternatively, report from the stored samples the self-return rate per condition against p_i(y^i).

### W5 (minor) — Impact Statement, p. 9 (versus App. A.1, p. 17)

**Finding.** The Impact Statement says label noise lowers exposure by spreading the weights, and reports only the median self-weight at training labels (0.93 at h=4, 0.15 at h=6). A.1 shows that an adversary who holds the labels and chooses the query y^i + lambda*u sends p_i to 1 for every h > 0, and all 2000 CIFAR-10 labels are hull vertices. Label noise therefore lowers exposure only at a fixed query, and the worst case stays at one. In DP terms the exact field needs delta = 1, sharper than A.1's delta >= 1/N. Read alone, the Impact Statement suggests h acts as a weak privacy parameter.

**Seat's quote.** "this raises the exposure of the favoured records, as label noise lowers it by spreading the weights (Theorem A.2)"

**Seat's proposed fix.** Qualify 'lowers it' as 'at a fixed query', and add one sentence on the chosen-query adversary and its consequence. Optionally state delta = 1 in A.1.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: Impact Statement, p. 9: "this raises the exposure of the favoured records, as label noise lowers it by spreading the weights (Theorem A.2)". The only exposure figures given are "median probability 0.93 at h = 4 and 0.15 at h = 6 over our 48 conditions". The chosen-query case appears only in A.1, p. 17: "the query y^i + lambda u ... sends p_i^(h) to 1 as lambda -> infinity, for every h > 0", with "all 2000 labels of our CIFAR-10 draw" hull vertices (confirmed in F.1, p. 76). A.1 states only "delta >= max_i p_i(y) >= 1/N". The Impact Statement's "no guarantee against replication" concerns the copy share, not exposure.
- Substantive: At y^i + lambda u, the log-odds of i against j are (|y^i - y^j|^2 + 2 lambda <u, y^i - y^j>)/(2h^2), which is linear and increasing in lambda, so p_i -> 1 for every h. A CPU check with 40 random labels in R^6 confirmed this at h = 0.5, 2 and 8, with the required lambda growing like h^2. At a fixed query, the favoured record's weight does not increase with h, so 'lowers it' is right per query. Every finite label set has an extreme point, so sup_y max_i p_i(y) = 1, and DP over all queries forces delta = 1; A.1's delta >= 1/N is correct but weak. Caveat for the fix: the worst case needs queries without a bound. Lambda -> infinity leaves the label range (in inpainting, the pixel box). On a bounded query domain, h does cap exposure, so the wording should say 'any query'.
- Smallest fix if it stands: In the Impact Statement, write: "as label noise lowers it at a fixed query by spreading the weights (Theorem A.2), though an adversary who holds the labels and may choose any query can still drive a hull-vertex record's exposure to one (Appendix A.1)". Optionally, add to A.1: "so over unrestricted queries the exact field is differentially private only with delta = 1".

### W6 (minor) — App. A.1 bullet 'Whether a blend leaks' (pp. 17-18), Impact Statement (p. 9), App. A.2 'Replication, membership and privacy' (pp. 19-20), reference list

**Finding.** The claims that blends add a harm and that records can be recovered from midpoints (a_j = 2z - a_i; odd cycles) are not connected to the literature on this setting. That literature includes leakage from released pixelwise image mixtures: InstaHide (Huang et al., ICML 2020) notes that 'Mixup alone is shown to be insecure'; Carlini et al. (2021) give instance-encoding attacks; Huang, Song, Tao et al. (2020) recover all images when each release mixes two. It also includes informed-adversary reconstruction (Balle et al., 2022). Optional additions: TPR at low FPR (Carlini et al., 2022) and the hypothesis-testing reading of DP (Kairouz et al., 2015) next to the A.1 bound.

**Seat's quote.** "Blends add a harm that verbatim outputs do not"

**Seat's proposed fix.** Add one or two sentences with these citations to the A.1 blend bullet and the A.2 privacy paragraph. Relate the noiseless, unmasked odd-cycle identity to these schemes, which add masks and random weights, without claiming a special-case relation.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: The reference list (pp. 9-13) contains none of InstaHide, the instance-encoding attacks, Huang et al. on two-image mixtures, Balle et al. (2022), Carlini et al. (2022, LiRA) or Kairouz et al. (2015). The A.1 blend bullet (pp. 17-18) cites only Carlini et al. (2023) and Pizzi et al. (2022). The A.2 'Replication, membership and privacy' paragraph (pp. 19-20) cites Carlini 2023, Somepalli 2023b, Duan 2023, Matsumoto 2023, Sesmat 2026 and Dockhorn 2023. The Impact Statement's "Blends add a harm that verbatim outputs do not" has no citation. A.1 does cite Dwork & Roth (2014) and Carlini et al. (2019).
- Substantive: Checked on the arXiv abstracts. InstaHide (arXiv:2010.02772, ICML 2020): "Mixup alone is shown to be insecure to some some efficient attacks". Huang, Song, Tao, Yin, Zhang, Zhuo (arXiv:2011.11877): when each image mixes two private images, they "recover all the private images with a provable guarantee". Carlini et al. (arXiv:2011.05315) "demonstrate practical attacks ... on InstaHide". Balle et al. (arXiv:2201.04845, S&P 2022) use an informed adversary who knows all points but one. On the optional ones: Carlini et al. (arXiv:2112.03570) set TPR at low FPR as the standard, and Kairouz et al. (arXiv:1311.0776) give the hypothesis-testing interpretation that underlies A.1's e^eps*0+delta bound. The relevance is genuine. The settings differ (random weights, sign masks, mixing with public images), so the finding is right to caution against claiming a special case.
- Smallest fix if it stands: Add one sentence to the A.1 blend bullet, and a clause to A.2's privacy paragraph: "Recovering private images from released pixelwise mixtures is known from attacks on instance encoding (Huang et al., 2020; Carlini et al., 2021; and, for two-image mixtures, Huang, Song, Tao et al., 2020), whose random weights and masks make recovery harder than for exact midpoints with a known pairing; reconstruction relative to side information is formalised by Balle et al. (2022)." Optionally, cite Carlini et al. (2022) and Kairouz et al. (2015) at the TPR/DP sentence.

### W7 (minor) — App. A.1, p. 17 ('ratio criterion'); Table 9 and F.1 (delta = 1.273, 0.899); Sec. 6 (distance delta); A.1 ((epsilon, delta)-DP); epsilon as time cutoff throughout

**Finding.** A.1 calls the Carlini Sec. 5.1 extraction criterion 'the ratio criterion', which clashes with the Yoon 'ratio test' in Table 9. delta denotes a distance (Sec. 6), the extraction-threshold multiplier (Table 9/F.1) and the DP failure probability (A.1). epsilon denotes both the time cutoff and the DP privacy loss. 'Copy' means exact equality in Sec. 1/Table 9 and a thresholded SSCD match in Sec. 7. Privacy readers parse these symbols first, and 'delta = 1.273' next to a DP discussion reads as an impossible DP parameter.

**Seat's quote.** "so the ratio criterion of Carlini et al. (2023, Section 5.1)"

**Seat's proposed fix.** Use 'extraction criterion' throughout. Give the threshold multiplier a symbol not otherwise used and subscript the DP pair. Write 'SSCD copy' wherever the thresholded sense is meant.

**Check (textual and merits): partly_confirmed**, severity fair, confidence high.

- Textual: (a) Confirmed. A.1, p. 17 (PDF lines 932-934) says "so the ratio criterion of Carlini et al. (2023, Section 5.1), the l2 distance to a record over 0.5 times the mean distance to the 50 nearest training images, flags it as a copy of both records or of neither." This is the only occurrence: main_conf.tex has one 'ratio criterion' (line 595), two 'extraction criterion' and 19 'ratio test', all of the latter for Yoon's test. One page earlier, A.1 (p. 16) calls the same criterion "the extraction criterion of Carlini et al. (2023, Section 5.1)". Table 9 (p. 74) lists it as 'Extraction' and uses 'Ratio test' for Yoon's nearest/second-nearest 1/3 test. F.1 (p. 73) claims that "Table 9 gives the one definition of each replication and leakage term that the paper uses". The same A.1 bullet then says, on p. 18, "the ratio test of Appendix F.1 fails it" (Yoon), and p. 17 line 916 has "nearest-neighbour ratio test". So within one bullet, 'ratio criterion' and 'ratio test' name two different instruments that give opposite verdicts on a midpoint.

(b) The overloading is real, but no page mixes two meanings:
- Sec. 6, p. 8: "within any distance delta of the atoms, which replication criteria measure".
- Table 9, p. 74: "at most delta times 0.5 times the mean distance to the 50 nearest; delta is calibrated on held-out images". Table 9 gives no value.
- F.1, p. 75: "delta = 1.273 flags 1% of them and delta = 0.899 flags 0.1%". These values appear only here, and p. 74-75 has no DP content.
- A.1, p. 17: "An (epsilon, delta)-differentially private sampler bounds that rate by e^epsilon * 0 + delta". This is the only DP sentence in the paper, and p. 17 has no extraction delta.
- epsilon := 1 - t is defined on p. 4. In A.1, epsilon occurs only in the DP sense.
- delta also denotes Dirac masses (delta_{a_i}, pp. 3-4), which the finding does not mention.
The claim that 'delta = 1.273' sits next to a DP discussion is false: the two are 58 pages apart.

(c) The word-level point holds, but the paper already handles it:
- p. 2: "share of outputs that copy some training record ... measured at a threshold (Table 9)".
- p. 8: "most still copy one image under self-supervised copy detection (Pizzi et al., 2022) and the criterion of Carlini et al."
- Table 9 separates 'Copy, copy share' (exact equality; used in 1, 4-6, A.1, Impact Statement, but not Sec. 7) from 'SSCD copy'. Its caption says "a share reported under one of them holds at its threshold only".
Every thresholded use names its instrument. Two looser uses remain: Table 9's Leak row ("returns a record, a copy of it") is redundant under its own exact Copy row, and p. 17 says Carlini's criterion "flags it as a copy".
- Substantive: I checked arXiv:2301.13188v1. Section 5.1 ('Untargeted Extraction') defines l(x^, x; S) = l2(x^, x) / (alpha * E_{y in S} l2(x^, y)) with alpha = 0.5 and n = 50. Calling it a 'ratio criterion' is accurate as a description, but it breaks the paper's own one-name glossary and collides with 'Ratio test'. That makes (a) a genuine, if small, clarity defect, and it sits in the very bullet that contrasts criteria.

On (b), Carlini's Definition 1 itself names the extraction threshold delta: "(l, delta)-Diffusion Extraction ... l(x, x^) <= delta"; Sec. 4.2 has "(l2, 0.15)". So the paper's delta = 1.273 is Carlini's own symbol applied to the normalised distance, and the Sec. 6 'distance delta ... which replication criteria measure' is the same notion. Privacy readers, the audience the finding invokes, know this delta. Each delta is defined in the sentence that uses it, so the 'impossible DP parameter' reading is unlikely. The proposed renaming of the threshold would break the link to the source. The only real outlier is the DP pair, in one sentence where epsilon multiplies zero.

(c) is a wording preference. The qualifiers and Table 9 already disambiguate.
- Smallest fix if it stands: On p. 17 (A.1), change 'the ratio criterion of Carlini et al. (2023, Section 5.1)' to 'the extraction criterion of Carlini et al. (2023, Section 5.1)'. Optionally write the DP pair as (epsilon_DP, delta_DP) in the single A.1 sentence. Keep delta for the extraction threshold, since it is Carlini et al.'s notation (Definition 1). Do not rename it. 'Copy' needs no change.

### W8 (minor) — Sec. 1, paragraph 'What the answer changes', p. 2

**Finding.** Sec. 1 attributes any copy-share reduction in a trained sampler to 'the fit, the finite cutoff or the discretisation'. That decomposition holds for deterministic integration of the same field, which is the paper's stated scope (Sec. 8; App. C.1). Deployed samplers are often stochastic, and under guidance a stochastic sampler's endpoint law differs from the guided flow's. They also run in latent space with a decoder and are evaluated with SSCD percentiles rather than the copy share. So the list is not exhaustive, and a privacy reader could misattribute observed mitigation effects in deployed models to imperfect fitting. The Impact Statement's 'comes from elsewhere' is the safer wording.

**Seat's quote.** "A reduction of that share in a trained sampler, measured at a threshold (Table 9), comes from the fit, the finite"

**Seat's proposed fix.** Add 'for a deterministic sampler of the same field' to the sentence, or use the Impact Statement's wording 'comes from elsewhere'.

**Check (textual and merits): partly_confirmed**, severity overstated, confidence medium.

- Textual: Confirmed. Sec. 1, 'What the answer changes', p. 2 (right column), reads: "Under the former the share of outputs that copy some training record tends to one ... A reduction of that share in a trained sampler, measured at a threshold (Table 9), comes from the fit, the finite cutoff or the discretisation, which we separate only for our own networks (Section 7; Appendix F.2)." The sentence names no sampler type and no latent space.

The nearby context scopes it only implicitly:
- p. 2, left column, just before: "Contributions. All concern the deterministic flow."
- p. 1: "it does not say what a trained sampler produces".
- Sec. 8, p. 8: "All results concern the deterministic flow, not stochastic samplers."

The expansions are explicitly scoped:
- A.1, pp. 16-17: "The bridge covers ... deterministic integrators of that ODE; the atoms are then latent codes of training images, not the images"; "for them what follows holds only if it is deterministic"; "a reduction of the copy share does not come from the limiting regression target ... We do not test where any reported reduction comes from."
- Impact Statement, p. 9: "so such a reduction comes from elsewhere. For latent diffusion this holds ... for deterministic samplers (Appendix C.1)".

The percentile point is already stated: A.1, p. 16 says "both report a percentile of an SSCD similarity, not the copy share", and the Impact Statement, p. 9, says "neither study measures the copy share".

So the main-text sentence gives a closed list that A.1 itself restricts to deterministic samplers.
- Substantive: The sentence concerns the copy share, the mass on training records. That depends on the support, not on the weights.

On stochastic samplers, Bradley & Nakkiran (arXiv:2408.09000 abstract) confirm that guidance under DDPM and under DDIM gives different laws. So the seat is right that the endpoint law differs. But Azangulov et al. (arXiv:2505.19367, Thm. 3 and Rem. 4), which the paper itself cites in A.2 (p. 19) and C.1/Table 8 (p. 37), prove the following: the exact-score reverse SDE with bounded guidance, which may depend on time and state, or with negative guidance w > -1/2 + eps, ends almost surely in supp p(.|c). Singular (atomic) conditionals are allowed. So for guided stochastic samplers the limiting copy share is still one, and a reduction again traces to the fit, the cutoff or the (SDE) discretisation. The seat's main argument therefore affects the weights, not the share.

Two real gaps remain:
- In latent samplers, decoded outputs D(E(x_i)) are not the training images. This is a fourth source, usually small.
- For stochastic samplers, the paper has no result outside Azangulov's scope, e.g. label averaging or w in [-1, -1/2]. Azangulov's result is also stated for a class with p(c) > 0, not for continuous label-noise labels.

The percentile point concerns which statistic a study reports, not the sources of a reduction of 'that share', and A.1 and the Impact Statement already address it. The misattribution harm is weak: the list is fit, cutoff and discretisation, not 'imperfect fitting' alone, and A.1 explicitly declines to attribute the deployed reductions.
- Smallest fix if it stands: Align the p. 2 sentence with A.1 and the Impact Statement. For example: '... does not come from the limiting regression target; for our own networks we separate the fit, the finite cutoff and the discretisation (Section 7; Appendix F.2).' Alternatively, insert 'for a deterministic sampler' as A.1 does. That is safe but narrower than needed, given Azangulov et al.

## Devil's Advocate

### M1 (major) — p. 2, the 'What the answer changes' paragraph; set against p. 1 Sec. 1, p. 7 Sec. 6 (Prop. D.1), p. 8 Secs. 8 and 9, and App. F.2 Table 16 (p. 80)

**Finding.** This is a so-what challenge, an unscored input to D6; the mathematics survives it. The paper's significance claims reach further than any regime in which its distinctions are shown to be visible. First, the complete answer needs priors strictly positive on a common support and combined across records, and the introduction says no deployed pipeline is known to perform that combination. Second, in the deployed regime (hard conditioning on shared labels) the paper has only local results, and none for three or more fields. Third, the atom-versus-blend distinction is a property of the limit t to 1 at fixed h. No regular network shares it (Prop. D.1), and by the paper's own account the two classes separate at a cutoff eps only where eps*B is small. Table 16 shows that label averaging, which in the limit only reweights, leaves 0.3235 of its sources within 0.05 of the midpoint at h = 0.05 and eps = 1e-3. So the p. 2 claims about memorisation theory and about guidance and composition rest on an object whose distinctions no trained or practically stopped sampler is shown to exhibit.

**Seat's quote.** "we know of no deployed pipeline that then averages, guides or composes such labels across records"

**Seat's proposed fix.** Minimum remedy: restate the significance claims of p. 2 at the scale of what is proved, and carry the finite-cutoff qualification (Sec. 8, Table 16) into that paragraph. Stronger, costlier option: a finite-cutoff version of Corollary 5.6 that gives the range of eps and B in which the threshold is visible, or a global result for shared labels.

**Check (textual and merits): partly_confirmed**, severity overstated, confidence high.

- Textual: The premises are quoted accurately. p. 1 Sec. 1: 'Noise augmentation (Ho et al., 2022) noises a per-record conditioning signal with a known bandwidth, but we know of no deployed pipeline that then averages, guides or composes such labels across records'. p. 2: 'with shared labels, where composition is deployed, the conjunction charges a tie for every w ≥ 0 (Section 5.5), a local result: there we have no global result and none for three or more fields'; Sec. 9 (p. 8) says the same. p. 7 Sec. 6: 'the atom-versus-blend dichotomy of Section 5 does not survive regular approximation; for the exact field it is a limit t → 1 at fixed h'. p. 8 Sec. 8: 'at a cutoff ε the two classes separate only where εB is small'. p. 80 Table 16, h = 0.05, B = 400, ε = 1e-3: 0.3235. However, the remedy the finding asks for is already largely on p. 2. The 'What the answer changes' paragraph itself says 'The partition is a limit t → 1 at fixed h: a positive cutoff leaves mass near a tie, which we do not bound uniformly in h (Section 8)'. It attaches 'with positive priors' and 'as t → 1' to the memorisation claims and to the composition threshold, and it limits the trained-sampler sentence ('which we separate only for our own networks'). Contribution 3 (p. 2) repeats 'These are limits at fixed h: at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. F.2)'. p. 1 says 'Little of it transfers, which we report as a scope result and a limitation, not as a contribution'. Checked against the rendered p. 2. The only thing p. 2 does not carry is the εB visibility caveat next to 'blends them as t → 1 above wc ≈ 4e−2B'.
- Substantive: I recomputed Table 16 by stiff Radau integration (rtol 1e-11) with bisection. h = 0.05, ε = 1e-3 gives x* = 0.41724 and fraction 0.3235; ε = 1e-4 gives 0.0331; h = 0.2 gives 0.0165 and 0.0015. All match the table, so the numerical premise and the quoted scope statements hold. The conclusion that 'no trained or practically stopped sampler is shown to exhibit' the distinctions is overstated. Table 21 (p. 92) counts the exact flow stopped at ε = 1e-5. Above wc it puts 834, 1798, 366, 136 and 443 of 2048 sources at the midpoint for B = 1–3. At w = 0 the residual is about 2Φ(Bε) − 1 ≈ 2e-5. Trained data predictors with the tie-centred input land within 24 of the exact 834 in all five seeds (812–843). Learned label averages and single-label guidance keep midpoint occupancy ≤ 0.001 (App. F.2, p. 85). Two things are genuinely unshown: standard networks without the oracle input (the paper says so itself), and large B. At large B, wc ≈ 4e^{-2B} is tiny and εB is not small, and there the paper itself says the classes do not separate. The significance challenge (no deployed pipeline in the regime; only local results for shared labels) is a legitimate D6 judgement. But the paper discloses it and does not overclaim. Its p. 2 claims (deciding which limits Liu & Zuazua leave open, the behaviour of the exact target, thresholds as t → 1) are stated at the scale of what is proved. As an item for revision, the actionable residue is one clause, so 'major' overstates it.
- Smallest fix if it stands: In the p. 2 guidance and composition sentence, after 'blends them as t → 1 above wc ≈ 4e−2B', add: ', a threshold that a sampler stopped at ε resolves only where εB is small (Section 8)'. Nothing else is needed: the finite-cutoff qualification is already in that paragraph and in Contribution 3.

### MIN-A (minor) — p. 1 Abstract; p. 2 Contribution 1; p. 8 Sec. 9 (compare Thm 5.2(a), Sec. 5.4 and Prop. 5.5 on p. 7, which all assume coefficients summing to one)

**Finding.** The sign rule is stated for all combinations with constant coefficients, but every theorem behind it assumes coefficients that sum to one. Read literally, the headline is false. The two-field combination v_p - v_q has coefficients 1 and -1, so its x-terms cancel: dx/dt = (m_p - m_q)/eps, and the endpoint is a smooth function of the source. In my CPU check on atoms +-1, with priors (0.7, 0.3) and (0.3, 0.7), none of 200 Gaussian sources ended within 1e-3 of an atom. The issue is term drift that a careful reader can resolve from the theorem statements and from the abstract's preceding mention of affine combinations, and every practical recipe is affine. No headline result is affected.

**Seat's quote.** "Among combinations with constant coeﬀicients, leaving the training set needs three or more fields, some subtracted"

**Seat's proposed fix.** Say affine combinations, or add 'summing to one', in the abstract, Contribution 1 and Section 9.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: The finding is confirmed. p. 1 Abstract: 'Among combinations with constant coefficients, leaving the training set needs three or more fields, some subtracted'. p. 2 Contribution 1: 'among combinations of exact fields with constant coefficients'. p. 8 Sec. 9: 'among combinations with constant coefficients, leaving the training set needs three or more fields'. Every supporting result is affine. Thm 5.1 uses a probability measure Π. Thm 5.2(a) uses 'c vp + (1 − c) vq' (p. 5). Sec. 5.4 says 'constant coefficients summing to one' (p. 5), and so does Prop. 5.5 (p. 7). The negative-prompt recipe has coefficients 'which sum to one' (p. 65). The seat missed four more unqualified uses: two on p. 2 ('among constant-coefficient combinations only a signed one of three or more fields can leave it'; 'For other constant-coefficient recipes ... Theorem 5.4 decide'), the Table 1 row label 'Three or more fields, constant coefficients' (p. 3), and the App. A.1 bullet (p. 17). Small anchor slip: Thm 5.2(a) and Sec. 5.4 are on p. 5, not p. 7. Partial mitigation: the abstract's preceding sentence says 'fixed affine combinations of two fields', and App. C.1 (p. 36) notes that CFG's 'coefficients sum to one'.
- Substantive: Correct, and stronger than stated. Write S = Σ c_k. Then Σ c_k v_{p_k} = (Σ c_k m_k − S x)/ε, so in τ = −log ε the flow is dx/dτ = Σ c_k m_k − S x. When S = 0 there is no restoring term. I integrated v_p − v_q on atoms ±1, priors (0.7, 0.3) and (0.3, 0.7), from 200 N(0,1) sources (Radau, rtol 1e-10). The endpoint map is smooth and monotone, with endpoints in [−2.52, 2.81] and no change between τ = 12 and τ = 18. One source fell within 1e-3 of an atom by chance and none within 1e-6. So the endpoint law is absolutely continuous; the seat's '0 of 200' depends on the seed, but its conclusion holds. When S < 0 even a single field breaks the literal rule. −v_p sends x0 ∈ (−0.537, 0.847) to the midpoint, probability 0.506 under N(0,1), and the other sources diverge. Controls with S > 0 stay on the atoms: (1+w)v_p − w v_q at w = 2, 2v_p − 0.5v_q and 0.3v_p + 0.2v_q all end within 1e-3 of an atom in 200 of 200 sources. At a two-atom tie the profile slope is S − Σ c_k m_k², which exceeds S for two fields. So the literal failure is confined to coefficient sums ≤ 0, which do not define samplers. Every practical recipe is affine and no result is affected, so minor is fair.
- Smallest fix if it stands: Write 'affine combinations' (or 'constant coefficients summing to one') in each place: the abstract, Contribution 1, the two p. 2 sentences ('constant-coefficient combinations' and 'constant-coefficient recipes'), the Table 1 row label, the App. A.1 bullet, and Sec. 9.

### MIN-B (minor) — p. 8 Sec. 9 (Conclusion), set against p. 1 Sec. 1 and p. 9 Impact Statement

**Finding.** The Conclusion says no known deployed pipeline produces strictly positive priors. The introduction implies otherwise. It says such priors arise whenever an identifying label is noised with a Gaussian of bandwidth h > 0, and that noise augmentation does exactly this to a per-record conditioning signal. The Impact Statement also says the results cover the Somepalli et al. (2023a) arm that adds Gaussian noise to text embeddings during training. What the introduction says is missing is narrower: a deployed pipeline that then averages, guides or composes such labels across records. This is an internal inconsistency in a peripheral scope claim.

**Seat's quote.** "These blend results need strictly positive priors, which no known deployed pipeline produces."

**Seat's proposed fix.** Replace the Conclusion sentence with the narrower statement from the introduction: no known deployed pipeline averages, guides or composes such labels across records.

**Check (textual and merits): confirmed**, severity fair, confidence high.

- Textual: The finding is confirmed. p. 8 Sec. 9: 'These blend results need strictly positive priors, which no known deployed pipeline produces.' Against this, p. 1 Sec. 1 says: 'Such priors arise when a label that identifies each example is noised with a Gaussian of bandwidth h > 0 during training ... Noise augmentation (Ho et al., 2022) noises a per-record conditioning signal with a known bandwidth, but we know of no deployed pipeline that then averages, guides or composes such labels across records'. The p. 9 Impact Statement says: 'this covers the arm of Somepalli et al. (2023a) that adds Gaussian noise to the text embedding during training'. Ho et al. (2022) is 'Cascaded diffusion models for high fidelity image generation' (references), the conditioning-augmentation scheme used by cascaded samplers. No passage reconciles the two statements.
- Substantive: The seat is right. In the paper's own framework, noising a per-record label with h > 0 makes p^(h)(y) strictly positive on all N atoms (Thm A.2). So by the introduction's own account, positive priors do arise in a pipeline that is used in practice. What is missing is a pipeline that combines such labels across records in a signed combination of three or more fields. A charitable reading ('positive priors combined across records') saves the intent but not the literal sentence. The error under-claims how far the positive-prior regime reaches. The 'only reweight' results and the Impact Statement's inference about Somepalli et al. depend on that reach. It over-claims no result, is peripheral, and is fixed by one sentence, so minor is fair.
- Smallest fix if it stands: In Sec. 9, replace the sentence with: 'These blend results need strictly positive priors combined across records; we know of no deployed pipeline that averages, guides or composes such labels.'

### MIN-C (minor) — p. 14, preamble of Appendix A, set against p. 2 Contribution 3 and p. 36 App. C.1

**Finding.** The preamble of Appendix A groups Theorems 5.1 and 5.2 as results whose fixed-strength core follows from prior work. Contribution 3 names positive mixtures (Theorem 5.1) as new. Appendix C.1 shows that the deduction from Jiang & Ma and Liu & Zuazua needs w+ >= 1, and that the remaining range (w+ strictly between 0 and 1) is Theorem 5.1 with two priors. So only Theorem 5.2 at a fixed w >= 0 has a core in prior work. The novelty boundary is therefore stated two ways. This under-claims rather than over-claims, but the originality judgement reads from these sentences.

**Seat's quote.** "Theorems 5.1 and 5.2, whose fixed-strength core follows from prior work"

**Seat's proposed fix.** Restrict the preamble clause to Theorem 5.2 and point to Appendix C.1.

**Check (textual and merits): confirmed**, severity fair, confidence medium.

- Textual: The finding is confirmed. p. 14 App. A preamble: 'Theorems 5.1 and 5.2, whose fixed-strength core follows from prior work, are stated here'. p. 2 Contribution 3: 'For fixed w ≥ 0 between two laws and some absolutely continuous schedules this follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) (App. C.1); new are positive mixtures, not fields of a mixed prior'. p. 36 App. C.1: 'The deduction needs w+ ≥ 1, or w+ ≤ 0 after the two priors are swapped; for 0 < w+ < 1 the comparison below fails, and that range is Theorem 5.1 with two priors.' p. 19 ('Our direct trajectory argument treats arbitrary probability mixtures') and p. 37 Table 8 ('This paper (Thms. 5.1, 5.2(c), 5.3, 5.4)') also credit Thm 5.1 as new. The preamble is the only passage that groups Thm 5.1 with prior work.
- Substantive: Mostly correct. The only fixed-strength case inside Thm 5.1 is negative guidance with w ∈ (−1, 0), that is, a two-prior mixture with 0 < w+ < 1. App. C.1 states that the Jiang & Ma / Liu & Zuazua deduction fails exactly there. On the natural reading, the preamble therefore contradicts C.1 and Contribution 3, and it under-claims. One nuance: the arXiv abstract of Liu & Zuazua (2605.12231v2) proves that every deterministic trajectory converges for convex or extrapolative combinations of finite atomic laws. So the convergence part of Thm 5.1(a), for two priors at a fixed weight, is prior work. Only the atomicity claim, the real core, is new. The seat's 'only Theorem 5.2 at a fixed w ≥ 0 has a core in prior work' is right for atomicity and slightly too strong if 'core' includes convergence. The seat already allows the reading in which 'fixed-strength core' refers to the pair's guidance case. This is a one-clause wording fix that bears on how novelty is perceived, so minor is fair.
- Smallest fix if it stands: On p. 14, write: 'Theorem 5.2, whose atomicity at fixed w ≥ 0 also follows from prior work (Appendix C.1), and Theorem 5.1 are stated here with their main-text numbers'.

### MIN-D (minor) — p. 1 Abstract, set against p. 2 Contribution 3, p. 8 Secs. 8 and 9, and App. F.2 Table 16 (p. 80)

**Finding.** The abstract says that positive mixtures, schedules and fixed two-field combinations only reweight the training examples. The body qualifies this as a limit t to 1 at fixed h, and warns that at a positive cutoff the mass near a tie is not bounded uniformly in h. Table 16 shows 0.3235 of the sources within 0.05 of the midpoint at h = 0.05 and eps = 1e-3, under label averaging. The word 'endpoints' in the abstract implies the limit t to 1, but the abstract gives no hint of the non-uniformity in h.

**Seat's quote.** "and fixed aﬀine combinations of two fields only reweight the training examples"

**Seat's proposed fix.** Add 'as t → 1 at fixed h' to that sentence of the abstract, matching Section 9.

**Check (textual and merits): partly_confirmed**, severity overstated, confidence medium.

- Textual: The omission is real. The p. 1 Abstract says 'positive mixtures of fields, bounded nonnegative guidance schedules of bounded variation and fixed affine combinations of two fields only reweight the training examples' without 'as t → 1 at fixed h'. Sec. 9 (p. 8) has 'only reweight the training examples as t → 1 at fixed h', and Contribution 3 (p. 2) has 'These are limits at fixed h: at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. F.2)'. Sec. 8 (p. 8) and Table 16 (p. 80) carry the cutoff caveat. But the abstract fixes its object in its first sentence: 'the endpoints of the deterministic flow of the exact conditional flow-matching field, the regression target'. 'When the priors are strictly positive ... as under Gaussian label noise' fixes h > 0. And 'Under hard conditioning ... a fixed average of two fields already blends' sets h = 0 against h > 0. That jump already shows the convergence cannot be uniform near h = 0.
- Substantive: The abstract's claim is correct as stated: at every fixed h > 0 the endpoint law is a reweighting of the atoms (Thms 5.1 and 5.2). The non-uniformity in h is about the exact field stopped at a finite cutoff, and the abstract claims nothing about that. Table 16, which I recomputed (0.3235 at h = 0.05, ε = 1e-3), qualifies finite-cutoff behaviour, not the endpoint statement. The proposed fix would not convey non-uniformity either; it mostly restates what 'endpoints' already implies. This is a consistency nicety between the abstract and Sec. 9, not a misleading claim, so grading it minor overstates what is a nit.
- Smallest fix if it stands: Optional: add 'as t → 1 at fixed h' after 'only reweight the training examples' in the abstract, matching Sec. 9.

