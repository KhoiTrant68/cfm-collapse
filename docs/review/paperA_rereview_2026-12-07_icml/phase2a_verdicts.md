[LEGACY-NO-CONTRACT]
# Phase 2A: Evidence Verdict (persuasion-blind), paper A re-review

- **Mode**: re-review in explicit legacy mode (`ARS_RE_REVIEW_LEGACY=1`). Records follow the field set of the archived `shared/contracts/re_review/legacy/v1_0/verdict_record.schema.json`. This markdown is not machine-validated. Extra context (obligation class, notes) sits in markdown outside the JSON blocks, so each JSON block keeps to the schema's fields.
- **round_id**: `paperA-rereview-2026-12-07-icml`
- **Phase-1 artifact read**: `phase1_precommitment.md`, file sha256 `fb7363c5ae912aa96ed9cc525ac243feb56ea2e723c740ed0e7b5def8d39758d`. I recomputed it before reading, and it matches the dispatch. The schema's `precommitment_hash` is defined over a JCS-canonical JSON artifact. The legacy Phase-1 output is markdown, so the file sha256 above is the binding hash. No JCS hash is invented.
- **Phase-1 output handling**: read as fenced data `<phase1_output>`. Every must_fix and should_fix verdict is assigned against the committed operationalization. Where a record allows it, `equivalence_policy: allowed` is applied, and each use is noted. There are no dissents.
- **Inputs read**:
  - `manuscript_original.txt` (Round-1 ICML PDF) and `manuscript_revised.txt` (current ICML PDF, 86 pp).
  - The revised PDF itself, `submit/A_icml/main.pdf`, read with `pdftotext -f 8 -l 10` for the page check.
  - `submit/A_icml/main.tex`, only for the App. C.7 Steps 4–5 mathematics and to locate source text.
  - The roadmap rows of the consider items in Round-1 `editorial_decision.md`.
  - To check one claimed statistic (NEW-4): `scripts/experiments/paperA_sscd_threshold.py` and `results/paperA_sscd_threshold_20261206/summary.json`.
- **Not read (withheld until 2B)**: `revision_response.md`, `S5_S12_author_reread.*`, every other `docs/` file, and git log messages. Nothing here relies on or anticipates the author's arguments.
- **Anchor convention**:
  - `l.N` is the review line number printed in the revised PDF.
  - `txt l.N` is the line of `manuscript_revised.txt`. It is used for captions and tables, which carry no printed line number.
  - `orig l.N` is a printed line number in the Round-1 PDF.
  - Quotes are verbatim from the revised text, apart from pdftotext ligature, spacing and math-layout artefacts.
- **Page limit (ICML: main body ≤ 8 pages)**: checked on the compiled PDF with `pdftotext -f 8 -l 9 -layout`.
  - §9 Conclusion ends on **page 8** at l.438: "whether trained compositional samplers come near the blends is open."
  - Page 9 opens with the AI Use Statement (l.440) and the Impact Statement (l.451), with References starting in the right column of page 9.
  - The main body therefore ends on page 8. **No page-limit violation.**

---

## must_fix

### REV-R1 (must_fix; verified_by EIC, Journal-Fit Reviewer / ICML SAC)

```json
{
  "item_id": "REV-R1",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.082-085 'We study this regime because it is the target of such per-record noised conditioning and because there every endpoint is determined, so interventions can be compared exactly.'",
    "text: l.085-088 'It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels, and our results do not say that such guidance only reweights.'",
    "text: l.088-093 'Under hard conditioning (h = 0) a fixed average of two conditional fields already blends (5); with shared labels the hard conjunction of two classes gives a tie of one example from each positive probability for every w ≥ 0, but where every source ends is not known (Theorem B.7).'",
    "table: Table 1 caption, l.110 'For shared class or text labels only local results hold (Theorem B.7).'",
    "text: Abstract l.036-039 'Under hard conditioning, the training regime of classifier-free guidance, a two-field average already blends, and for labels shared by many examples only local results hold.'"
  ],
  "change_summary": "§1 now gives an explicit, non-ordering reason for studying the positive-prior regime, says that the results do not cover shared-label CFG, and states Thm B.7's conclusion in words. The Table 1 caveat is kept, and the abstract no longer cites appendix theorem numbers.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- (a) The stated reason uses no worst-case or ordering language. §1 l.038-039 adds "No result here orders the leakage of a trained sampler below that of the exact field."
- (c) The main-text summary matches Thm B.7(c) as stated (txt l.2215-2219): "a two-class conjunction ... at a tie z = (a + b)/2 ... has Pr(X1 = z) > 0 for every w ≥ 0", and B.7 does not classify the endpoint law. The summary leaves out B.7's unique-nearest-atom hypotheses. A summary may do that.
- None of the MADE_WORSE discriminators fires.

### REV-R2 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R2",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.100-107 'What transfers to trained samplers. One inference transfers: an intervention that only reweights the exact field leaves the regression target on the training set, so any reduction of copying it brings in a trained network comes from the fit and may shrink as the fit improves. The atom-versus-blend dichotomy does not transfer. A learned field with integrable Lipschitz bounds has an atomless endpoint law (Proposition D.1), and we bound neither its mass near a blend nor its distance to the exact field.'",
    "text: l.133-140 'standard velocity networks miss it, and networks reach it only with an input centred at a known tie (Table 2). Conversely, trained label-noise networks produce blend-like outputs that the exact field excludes (Section 7). The theorems therefore say which interventions change the target, not what a trained sampler returns.'",
    "text: §9 l.435-438 'These statements say which interventions change the regression target, not what a trained sampler returns; whether trained compositional samplers come near the blends is open.'",
    "text: App. A.1 l.767 'What this means in practice. Every statement below concerns the exact field, not a trained model.'"
  ],
  "change_summary": "The §1 'What this means in practice' paragraph is replaced by one contiguous passage, 'What transfers to trained samplers'. It names the one inference that transfers and the dichotomy that does not, and cites Prop. D.1 and Table 2. §9 is rewritten to match it, and the old practice paragraph moved to App. A.1.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- (c) The successor practice text (App. A.1 bullets) and §9 make no transfer claim beyond the passage. A.1 l.799-800 says the rankings do not transfer to "our trained image networks".
- The §6 caveat is retained in place ("so the atom-versus-blend dichotomy does not survive regular approximation (Section 1)", l.383-384).
- The abstract's "None of this is shown for trained samplers" (l.039-040) sits slightly awkwardly beside "One inference transfers". The transferred inference concerns the regression target, not sampler output, so this is not a contradiction.
- A.1 l.764-765 still points to a §1 paragraph of the old name. See NEW-3.

### REV-R3 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R3",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.253-261 'Theorem 5.2. Let p, q ∈ PN+. (a) For every c ∈ R, the field c vp + (1 − c) vq has unique Carathéodory trajectories on [0, 1), every trajectory converges to a point of C′, and the initial points whose limit is not an atom form a Lebesgue-null set. (b) ... (c) The conclusion of (a) holds for (1 + w(t)) vp − w(t) vq with w : [0, 1) → [0, w̄] measurable and of bounded variation on some [t0, 1).'",
    "text: l.193-208 'Notation and template. Time τ = − log ε; scale β = t/ε2 → ∞; atoms A = {a1,...,aN}; candidates C ⊆ C′ (4). ... Θ the same combination of posterior covariance traces, so divx(m̄ − x) = βΘ − d. (S1) Convergence. Under the continuity and limit-point conditions on m̄ of Lemma C.2, ∫|ẋ|2 dτ < ∞ implies x(τ) → z ∈ C′. (S2) Null off-support basins. If every trajectory converges and ∫(βΘ − d) dτ → +∞ along every trajectory with a limit z ∉ A, these initial points form a Lebesgue-null set (Lemma C.3).'",
    "text: §5.5 l.362-365 'For the conjunction at any two-atom tie (restricted log-odds ±B, 0), in any training set and dimension, the midpoint has positive probability under N(0, Id) exactly when w > wc (Corollary C.13).'",
    "table: Table 3, txt l.566-576 'From appendix Table 8: eigenvalue signs of Γ, not its trace, decide. ... triangle, d = 2 2 wc sink −0.537 0.1406; rectangle, d = 2 1 saddle −0.572 0.0000; rectangle, d = 2 5 sink −3.717 0.2461'"
  ],
  "change_summary": "Thm 5.2 is now a formal statement in parts (a)–(c) with its measurability and bounded-variation hypotheses. A notation-and-template box defines β, Θ, C, C′ and states (S1) and (S2). Cor. C.13 is stated in §5.5, and Table 3, an in-text numerical extract of appendix Table 8, supports §7. All of this fits within 8 pages.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- (a) The C versus C′ distinction is explicit: Thm 5.1 gives limits in C (l.218), and Thm 5.2(a) gives limits in C′.
- (c) The nearest-neighbour hypothesis of C.13 sits in the same paragraph: "Let z be the midpoint of atoms a, b with nn(z) = {a, b}" (l.356-357).
- MADE_WORSE check: Thm 5.3, Thm 5.4 and Prop. 5.5 are still stated in full in the main text (l.230-262, l.308-328, l.373-l.384 col. 1). The main body ends on page 8.
- Minor, pre-existing: the Thm 5.3 sketch uses the appendix equation number "(21)" and the barrier constant κ without defining them. Both were already in Round 1, so they are not new undefined symbols.

### REV-R4 (must_fix; verified_by EIC)

```json
{
  "item_id": "REV-R4",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: Contribution 1, l.100-106 'A sign rule for leaving the training set. With positive priors, among combinations of exact fields with constant coefficients, leaving the training set needs three or more fields, one of them subtracted'",
    "text: §9 l.426-429 'With positive priors and among combinations of exact fields of the unmodified data with constant coefficients and no added noise, leaving the training set needs three or more fields with a subtracted one, intermediate at a two-atom tie.'",
    "figure: Figure 3 caption, txt l.1051-1052 'With positive priors, of the interventions in this map, which combine exact fields of the unmodified data without added noise, only the signed combination of three fields in (e) leaves the training set.'",
    "table: Table 1, l.112-113 caption 'Endpoint noise (last row) adds noise and lies outside the class, combinations of exact fields of the unmodified data, of our headline.' and row l.130 'Outside the class: endpoint noise ρ > 0'",
    "text: Abstract l.015-020 'We study interventions that combine exact fields of the unmodified training data, with no added noise, for priors strictly positive on a common finite support'"
  ],
  "change_summary": "The 'composition is the only intervention in this map' headline is gone from Contribution 1, §9 and Figure 3. Each occurrence now names the class (combinations of exact fields of the unmodified data, constant coefficients, no added noise), and Table 1 marks endpoint noise as outside that class.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- "only intervention" occurs nowhere in the revised manuscript.
- Table 1 read row by row: within the named positive-prior class, only the conjunction row (three fields with one subtracted) leaves the atoms, and the headline names it. The h = 0 averaging row is outside "with positive priors".
- Figure 3 is in App. A.1, as in Round 1. Its residual "in this map" is now defined inline.
- The Impact Statement says "Moving the support requires a change such as endpoint noise", which is consistent with the headline.

### REV-R5 (must_fix; verified_by R3, Perspective)

```json
{
  "item_id": "REV-R5",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: l.035-039 'to a data holder who wants an idealised, memorising-limit reference: what a sampler that fits the regression target exactly returns. No result here orders the leakage of a trained sampler below that of the exact field.'",
    "text: App. A.1 l.796-798 'can rank the records the exact field returns for any label, as an idealised reference; no result orders the leakage of a trained sampler below it, and trained networks produce blend-like outputs that the exact field excludes (Appendix F.1).'",
    "absence: 'worst' occurs only once in the revised manuscript, at l.4548 ('worst case: handoff tolerance 10−9'), a numerical-tolerance usage; no 'conservative', 'upper bound on risk' or 'bounds what a trained sampler leaks' phrasing for the exact field anywhere, Impact Statement included",
    "text: App. F.2 l.4324 'one seed places 0.92 of its sources at the midpoint' and App. F.1 l.3815 'it is 0.170 at both bandwidths'"
  ],
  "change_summary": "Branch A. The 'worst-case reference' wording is removed from §1 and App. A.1 and replaced by 'idealised, memorising-limit reference', plus an explicit statement that no ordering result exists. A.1 now points to the F.1 counter-evidence, and F.1 and F.2 keep both numbers.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

The Impact Statement says a data holder "needs all three to rank the records, and so would an adversary" (l.467-469). This is not presented as conservative for blend-type leakage.

### REV-R6 (must_fix; verified_by EIC; DA-only source)

```json
{
  "item_id": "REV-R6",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: Abstract l.025-033 'Leaving the training set needs a signed combination of three or more fields, and at a tie of two examples the subtracted field must have intermediate prior log-odds. The conjunction of compositional generation is such a combination ... some negative-prompt recipes also qualify.'",
    "text: Contribution 1, l.100-106 'leaving the training set needs three or more fields, one of them subtracted; at a two-atom tie the subtracted field must have intermediate prior log-odds, which a negative prompt against the other atom lacks (Prop. 5.5, Table 7). The conjunction and some negative-prompt recipes qualify.'",
    "figure: Figure 3 caption, txt l.1051-1057 'only the signed combination of three fields in (e) leaves the training set ... this is the conjunction of compositional generation (Section 5.5).'",
    "text: §9 l.426-433 'leaving the training set needs three or more fields with a subtracted one, intermediate at a two-atom tie. ... the conjunction blends exactly when w > wc (7), and some negative-prompt recipes blend too'",
    "text: Impact Statement l.459-462 'the blends reached by signed combinations of three or more fields, such as the conjunction of conditions or some negative-prompt recipes, are combinations of training records.'",
    "text: §5.5 l.365-368 'A positive prompt for a with a milder negative prompt that also favours a subtracts an intermediate field too, and sends 0.316 to the midpoint in our computation.'"
  ],
  "change_summary": "All five surfaces now place the mechanism in signed combinations of three or more fields and name the conjunction as an instance, not the mechanism. The negative-prompt recipe is named in the main text with its 0.316 value, and App. F.2 (l.4045), Table 7 and Figure 7 keep the 0.316 result.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Notes:
- (d) The Abstract, Contribution 1 and §9 use "needs", which is the necessity form. None of the surfaces says "blends whenever".
- The equivalence policy is applied to Figure 3 and the Impact Statement. They state "signed combination of three (or more) fields" and do not mention the intermediate-log-odds refinement. That refinement applies only at a two-atom tie, and Contribution 1 itself states the general rule as "three or more fields, one of them subtracted". So the two surfaces carry the general sign rule correctly, and neither attributes blending to composition alone.
- The §9 statement "the conjunction blends exactly when w > wc (7)" is not a sufficiency claim for the sign rule. It has lost its "two-atom" qualifier, which is recorded as NEW-1 and does not change this verdict.

### REV-R7 (must_fix; verified_by EIC; DA-only source)

```json
{
  "item_id": "REV-R7",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: App. A.1 l.801-806 'A sign rule marks the boundary. ... a signed combination of three or more fields can, and at a two-example tie a combination with constant coefficients does so only when an intermediate field is subtracted. The conjunction is one such combination, and there the blend arises for conditions that conflict at a tie, favouring different examples; a positive prompt with a milder negative prompt that favours the same example is another, and it too can blend (Appendix F.2).'",
    "text: §5.5 l.322-326 'The blend is thus a property of conjunctions of conditions that conflict at a tie, favouring different examples: if both favour the same example, the subtracted unconditional field is not intermediate'"
  ],
  "change_summary": "The App. A.1 general claim that 'the composed conditions favour different examples' is replaced by the Prop. 5.5 necessary sign condition. The 'favouring different examples' reading is restricted to the conjunction, matching §5.5, and the same-example negative-prompt counter-instance is added.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

No other A.1 sentence states the general requirement, and the gloss uses "only when", so it does not state the condition as sufficient.

---

## should_fix

### REV-S1 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S1",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: Abstract l.012-016 'We characterise the exact conditional flow-matching field, the regression target that a network is fitted to, and ask which sampling interventions move its endpoints off a finite training set.'",
    "text: Abstract l.033-036 'In any dimension, the signs of the eigenvalues of a signed posterior covariance decide whether a hyperbolic profile attracts an open set of sources.'",
    "text: Abstract l.027-028 'the subtracted field must have intermediate prior log-odds'",
    "absence: no appendix theorem number in the abstract (Round-1 '(Theorems B.5 and B.7)' removed)"
  ],
  "change_summary": "The abstract is rewritten. It opens with the question, drops appendix theorem numbers, and states the sign rule in words. The lead result is the reweighting list and the sign rule, with the wc threshold third, and 'hyperbolic profile', 'signed posterior covariance' and 'intermediate prior log-odds' are left unglossed.",
  "residual_gap": {
    "text": "Gloss or paraphrase 'hyperbolic profile' and 'intermediate prior log-odds' in the abstract (criterion (b)). Optionally move the two-atom threshold forward as the lead result (criterion (a)).",
    "residual_magnitude": "consider"
  },
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

Criterion status: (a) is half met: the question leads, but the threshold is not the lead result. (b) is not met for two of the three flagged terms. (c) is met.

### REV-S2 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S2",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: Contribution 3, l.082-090 'At fixed strength this follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2), which treats exactly two laws and schedules whose deviation from the limit is square integrable in log time; new are arbitrary mixing measures, which are not fields of a mixed prior, and schedules of bounded variation with jumps or slow approach (Lemma C.4).'"
  ],
  "change_summary": "Contribution 3 now names the prior-covered schedule class (deviation square-integrable in log time) and states that the new part is schedules with jumps or slow approach.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

The equivalence policy is applied: "absolutely continuous" is not written out, but the square-integrable-in-log-time class is the prior-work class the criterion names.

### REV-S3 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S3",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: Contribution 2, l.091-094 'at a hyperbolic profile a spectral test decides whether a blend attracts an open set in any dimension (Thm. 5.4). Outside the two-atom and symmetric configurations its matrix threshold is sufficient, not exact.'",
    "text: Abstract l.030-036 'for two examples it sends positive probability to their midpoint exactly above wc = 1/sinh2 B ... In any dimension, the signs of the eigenvalues of a signed posterior covariance decide whether a hyperbolic profile attracts an open set of sources.'"
  ],
  "change_summary": "The contribution list now states that the matrix threshold is exact only in the two-atom and symmetric configurations and sufficient elsewhere. The abstract claims an exact threshold only for two examples and describes the spectral criterion as a test at a given profile.",
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

The equivalence policy is applied to the abstract. It does not mention symmetric configurations, but it makes no exact-threshold claim beyond two atoms, and its "in any dimension" is tied to a per-profile test, which the criterion explicitly allows. No fold-case proof was added, and that part is optional. The unqualified "the conjunction blends exactly" in §9, which is outside this item's surfaces, is recorded as NEW-1.

### REV-S4 (should_fix; verified_by EIC)

```json
{
  "item_id": "REV-S4",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: §7 l.433-437 'Wherever the theorems exclude a blend, the computed endpoints lie at the atoms (appendix Table 14); this fixed-step RK4 stress test cannot detect an attracting tie, so it is a sanity check that cannot fail.'",
    "text: §7 l.415 'Exact fields. The checks that could fail are these.'",
    "text: §7 l.411-413 'Exact-field computations are finite-time evaluations, not proofs; where they can fail they agree with the theorems (Appendices A.4 and F).'"
  ],
  "change_summary": "The RK4 stress test (now Table 14) moves from first to last place in §7 'Exact fields' and is labelled 'a sanity check that cannot fail'. It still sits in the paragraph that opens 'The checks that could fail are these', and that paragraph still begins with the result 'computed endpoints lie at the atoms'.",
  "residual_gap": {
    "text": "Move the RK4 sentence out of the 'checks that could fail' paragraph, or drop it from the main text, so that the paragraph's opening claim does not contradict its last sentence.",
    "residual_magnitude": "consider"
  },
  "verified_by": "EIC",
  "applied_criterion": "precommitted"
}
```

The label itself was already present in Round 1 ("a consistency check that cannot fail", orig l.380-381). The revision adds a contradiction with the new paragraph heading.

### REV-S5 (should_fix; verified_by R1, Methodology / ODE dynamics)

```json
{
  "item_id": "REV-S5",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: App. C.7 Step 4 (main.tex l.4436-4470; PDF ~l.3040-3060) 'K0 = max{λ0−1, 1} ... Let CN ≥ 1 be a fixed norm-equivalence constant ... Cχ = sup‖Dχ‖, Ccut = 1 + 2Cχ. ... Choose δ > 0 once and for all so that δ ≤ 1/(16 CN Ccut K0). Now take ϱ = ϱδ/CN /CN from the hypothesis and increase T ≥ Tδ/CN ... These choices are fixed for every starting time T′ ≥ T.'",
    "text: App. C.7 Step 4 'If two inputs have sup-distance ∆, their outputs have distance at most q∆, q = CN Ccut δ K0 ≤ 1/16 < 1.' and 'for |s0| + |η0| ≤ ϱ/4 the fixed point has size at most 3ϱ/8 < ϱ/2. Consequently the cutoff is inactive'",
    "text: App. C.7 Step 5 '‖D(ξ,η)R‖ + ‖D(ξ,η)E‖ ≤ CK(β−1 + β2 e−cβ) → 0 ... In particular, the coupling derivative satisfies sup_{|y|,|η|≤ϱδ} ‖Dη f(y, η, τ)‖ ≤ sup_{K×{|η|≤rη}} ‖Dη R‖ ≤ δ/3, τ ≥ Tδ.'"
  ],
  "change_summary": "App. C.7 Step 4 now names every constant (K0, CN, Cχ, Ccut) and fixes δ once before ϱ and T. It closes the contraction (q ≤ 1/16) and fixed-point estimates with these constants and gives an explicit Lipschitz constant CN/(1 − q) for the graph. Step 5 derives the |Dη f| ≤ δ/3 bound from Step 2's β2 e−cβ estimate.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Branch A is met. I checked the mathematics of the new text, not just its presence:
- **Order of choices.** δ is chosen first, then ϱ = ϱ_{δ/CN}/CN, then T. Cχ is the derivative bound of the unscaled cutoff, so δ does not depend on ϱ and is not shrunk afterwards.
- **Moving to the max norm.** With CN ≥ 2 (≥ √3 suffices), the ‖·‖*-ball of radius ϱ lies in the Euclidean region where |Df| + |Dg| ≤ δ/CN. Then |Df·h| ≤ (δ/CN)√3‖h‖* ≤ δ‖h‖*, because Γ is symmetric, its eigenspaces are orthogonal, and so |(y,η)| ≤ √3‖·‖*. This is correct.
- **Cutoff estimate.** On the ϱ-ball, |f| ≤ |f(0,0,τ)| + δϱ ≤ 2δϱ. Then ‖D(χf)‖ ≤ δ + Cχϱ⁻¹·2δϱ = Ccut·δ. This is correct.
- **Contraction.** The kernel integrals are ≤ λ0⁻¹ (stable and unstable, weighted by β, using ∫^∞β = ∞) and ≤ 1 (normal), all ≤ K0. With the projections absorbed in CN, q = CN·Ccut·δ·K0 ≤ 1/16. This is correct.
- **Size of the fixed point.** The inhomogeneous part is ≤ CN·K0·2δϱ ≤ ϱ/(8Ccut) ≤ ϱ/8, so data with |s0| + |η0| ≤ ϱ/4 give a fixed point of size ≤ 3ϱ/8 < ϱ/2, where χ ≡ 1. The cutoff is inactive. This is correct.
- **Step 5.** It builds ϱ_δ = min{r_y, r_η}, with r_y taken from ‖DQ‖ ≤ δ/3 and r_η from Step 2 on K = B̄(ξ⋆, r_y). It then chooses T_δ so that C_K(β⁻¹ + β²e^{−cβ}) ≤ δ/3. The total is ≤ 2δ/3, and f(0,0,τ), g(0,0,τ) → 0 hold. The derivation is valid. Bounding the η-derivative by the second-derivative rate β²e^{−cβ} is loose, since the first derivative is O(βe^{−cβ}), but that is harmless.
- **Residual imprecision, too small for a residual.** CN is defined only as "a fixed norm-equivalence constant accounting for the projections" and is then raised to ≥ 2. The Claim is stated for ϱ and proved for ϱ/2, which the text acknowledges.

### REV-S6 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S6",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "figure: Figure 2 caption, txt l.491-493 '(b) Midpoint probability P0 under π0, divided by the prefactor of the formal near-threshold law, against w/wc − 1: exact-flow computations (Table 16) collapse on that law, P0 ≃ √(2/π)(w/wc − 1)/cosh B (dashed).'",
    "text: §7 l.417-419 'the midpoint probability of Theorem 5.3 is zero below wc and grows linearly just above it, as a formal near-threshold law predicts (Figure 2(b)).'"
  ],
  "change_summary": "The Figure 2 caption and §7 now both call the near-threshold law 'formal'.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Branch A is met. "Formal" implies that continuity and linearity at wc are not proved. One wording remains assertive: the panel title in the figure graphic, "(b) The blend starts linearly at wc" (txt l.456). The graphic is not part of the criterion surfaces (caption and §7), so this is noted but is not a residual.

### REV-S7 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S7",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: §7 l.415-424 'The checks that could fail are these. On the line, with stopping rules taken from the proofs (stiff Radau and bisection), the midpoint probability of Theorem 5.3 is zero below wc and grows linearly just above it, as a formal near-threshold law predicts (Figure 2(b)). The spectral classification agrees in every row that can test it (Table 3; all rows in appendix Table 8), including saddles with negative trace that (S2) alone cannot exclude; interval arithmetic certifies that each sink row has Γ(0) ≺ 0 and a positive basin probability.'",
    "text: §7 l.430-433 'these illustrate the two-atom theorem in high dimension, not a realistic label-noise setting, and the fractions are uncertified magnitudes of a probability that Corollary C.13 makes positive.'"
  ],
  "change_summary": "§7 now lists the checks that could fail and what each tests (the formal near-threshold law, the spectral classification including negative-trace saddles, and Prop. 5.5 on random combinations). It describes the CIFAR-10 fractions as uncertified magnitudes of a probability positive by Cor. C.13, and says the interval bounds certify Γ(0) ≺ 0.",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

The opening blanket sentence remains (l.411-413), but it is no longer the only description, so criterion (a) is met. "And a positive basin probability" follows from Γ(0) ≺ 0 through Thm 5.4(a) or Prop. F.4. It is not presented as independent evidence.

### REV-S8 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S8",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: App. F.2 l.4187-4193 'The triangle and the simplex are written in closed form ... the triangle's vertices lie at 30◦ + 120◦k ... No linear-algebra routine chooses the orientation, so Table 15 and the face masses and certified checks of this appendix are regenerated exactly on any build. An earlier version ... gave 0.1396, 0.6865 and 0.0186 where the table now gives 0.1406, 0.6777 and 0.0205.'",
    "text: App. F.2 l.4064-4066 'agree within sampling error for the triangle and the simplex, whose atoms come from a singular value decomposition that linear-algebra libraries may return rotated.'",
    "text: App. F.2 l.4601-4602 'the table is computed from the archived runs by paperA_e7_summarize_nd.py, which reproduces every entry.'",
    "text: App. C.9 l.3556-3566 'we measure the length of the interval of initial points ... (results/paperA_proofs_20261203/wc_case/critical_tie_embedded_check_backward.json ...)'",
    "text: App. F.2 l.4687 'Artifacts. Every results/ path in this paper is the same relative path in the supplementary archive'"
  ],
  "change_summary": "The orientation is fixed by construction and the triangle/simplex table (now Table 15) is rerun with old-versus-new values. The d = 8/32 table is tied to paperA_e7_summarize_nd.py, the 'partial' critical-tie check is replaced by a completed backward-integration check with reported lengths, and results/ paths are mapped to the archive. One stale sentence in App. F.2 still says the triangle/simplex atoms come from a possibly rotated SVD.",
  "residual_gap": {
    "text": "Delete or correct the stale App. F.2 sentence (l.4064-4066) saying that the triangle and simplex atoms 'come from a singular value decomposition that linear-algebra libraries may return rotated', which contradicts the new closed-form construction (l.4187-4191).",
    "residual_magnitude": "consider"
  },
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

Status by part:
- (a) is met except for the stale sentence, which falls under the criterion's clause "the text no longer says the orientation depends on the linear-algebra build".
- (b) is met. The script is named as the one that reproduces the table. It is not called "canonical", and it is not in the reproducibility-statement list (l.745-759), but it is named in the paragraph that reports the table.
- (c) is met. The check is completed and reported: lengths at τf = 3…8 and at 0.8, 1, 1.5 wc.
- (d) is met.

### REV-S9 (should_fix; verified_by R1)

```json
{
  "item_id": "REV-S9",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: Abstract l.033-036 'the signs of the eigenvalues of a signed posterior covariance decide whether a hyperbolic profile attracts an open set of sources.'",
    "text: Contribution 2, l.091-093 'at a hyperbolic profile a spectral test decides whether a blend attracts an open set in any dimension (Thm. 5.4).'"
  ],
  "change_summary": "The abstract and Contribution 2 no longer claim that the test decides Pr(X1 = z). They claim only that the test decides whether a given hyperbolic profile attracts an open set, which is Thm 5.4(a)/(b).",
  "verified_by": "R1",
  "applied_criterion": "precommitted"
}
```

The alternative branch of the criterion is met. At a hyperbolic profile, Γ ≺ 0 or Γ has a positive eigenvalue, so (a)/(b) do decide the open-set question exactly.

### REV-S10 (should_fix; verified_by R2, Domain)

```json
{
  "item_id": "REV-S10",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: App. D l.3580 'Part (a) is a standard property of flows with integrable Lipschitz bounds, recorded for completeness; the new part is (b).'",
    "text: Contribution 4, l.091-097 'What transfers to a learned field. A regular network has no endpoint atom, a standard property of Lipschitz flows; in one dimension a data predictor ends at the fixed points of its prediction, and the attracting ones carry mass (Prop. D.1) ... Standard velocity MLPs in d ≤ 2 miss the blend; networks find its basin only with an oracle input centred at a known tie (Sec. 7).'",
    "absence: no reference for Prop. D.1(a) in App. D or Contribution 4 (no DiPerna–Lions or ODE/transport text cited there; 'DiPerna' does not occur in the manuscript)"
  ],
  "change_summary": "Prop. D.1(a) is now labelled standard in App. D and in Contribution 4, and Contribution 4 is recentred on D.1(b) and the velocity-versus-data-predictor contrast. No reference is given for the standard part.",
  "residual_gap": {
    "text": "Cite a source for Prop. D.1(a) (DiPerna–Lions 1989, or Hartman 2002, which is already in the bibliography, or another ODE/transport text) at the 'standard property' sentence in App. D.",
    "residual_magnitude": "consider"
  },
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

Status by part: (b) and (c) are met. (a) is met for the label but not for the citation.

### REV-S11 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S11",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "table: Table 4 (glossary), txt l.948-950 'blend: an off-support point that the endpoint law charges with positive probability; analogous to a spurious attractor (Pham et al., 2025), but of the exact field and only under a signed combination of fields'",
    "text: §3 l.198-201 'a blend is an off-atom point with positive endpoint mass, analogous to a spurious attractor (Pham et al., 2025) but of the exact field.'"
  ],
  "change_summary": "'A spurious attractor' becomes 'analogous to a spurious attractor' in both the glossary (now Table 4) and §3. The glossary states both differences, but §3 states only one ('of the exact field').",
  "residual_gap": {
    "text": "Add the second difference (it needs a signed combination of fields) to the §3 'Terms' sentence, or drop the analogy there and point to Table 4.",
    "residual_magnitude": "consider"
  },
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

The criterion requires "anywhere else the manuscript links a blend to a spurious attractor ... the same place states at least the two differences". Contribution 4's "analogous to the spurious attractors" concerns learned data-predictor fixed points, not blends, so it is out of scope.

### REV-S13 (should_fix; verified_by R2)

```json
{
  "item_id": "REV-S13",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: §6 l.371-373 'Small regression loss is known to control the endpoint under a Lipschitz bound (Benton et al., 2024, Theorem 1), a sufficient condition.'"
  ],
  "change_summary": "The §6 attribution changes from 'controls the endpoint only with a Lipschitz bound' to a sufficient condition under a Lipschitz bound.",
  "verified_by": "R2",
  "applied_criterion": "precommitted"
}
```

App. F.2 l.4287-4288 keeps "Small loss does not decide the endpoint without control of the field's regularity (Benton et al., 2024, Section 3, discussion of Assumption 3)". This is a weaker, non-theorem claim, and the same passage supports it with its own counterexample: the velocity network has the smaller held-out excess risk but misses the boundary layer (l.4285-4287). It is attributed to Benton's discussion, not Thm 1, so it does not trigger the necessity clause.

### REV-S15 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S15",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: §7 l.400-407 'Networks trained with label noise match the second moment of the label-noise reference in d = 2, not on CIFAR-10. Sampling with label noise and no composition, they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images, and 0.170 of those are nearer in SSCD feature space to a pair average than to either image (appendix Table 10), where the exact field ends on an image.'",
    "table: Table 10, txt l.3836-3837 'off-support 4 0.155–0.177; 6 0.260–0.281'",
    "text: App. F.1 l.3814-3816 'The share of samples that are nearer in feature space to the pair's pixel average than to either endpoint ... is 0.170 at both bandwidths'"
  ],
  "change_summary": "§7 now reports the trained-network off-support fractions (0.168 and 0.276, the seed means within Table 10's ranges), the SSCD blend-like share 0.170, and the contrast that the exact field ends on an image. All of this fits within page 8.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

The numbers agree with App. F.1. The pointer "(appendix Table 10)" covers the off-support fractions, while the 0.170 is in the F.1 text, not the table. The share's definition omits the cosine-threshold condition (see NEW-4).

### REV-S16 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S16",
  "verdict": "PARTIALLY_ADDRESSED",
  "evidence_anchor": [
    "text: §1 l.140-142 'Fixed-step samplers are no mitigation: in our positive control, fixed-step RK4 lands on the blend or leaves it depending on how the field is coded (Appendix F.2).'",
    "text: Impact Statement l.479-482 'Fixed-step sampling is not a mitigation: in our positive control, fixed-step RK4 ended at the blend when the field was coded through logits and left it when coded in a blow-up coordinate.'",
    "text: App. F.2 txt l.5261-5267 'With the field coded through the logits ... it ends at the midpoint exactly the sources in the basin ...: fractions 0, 0.049, 0.410 and 0.988, against basin probabilities 0, 0.050, 0.406 and 0.991 under π0. This agreement is a rounding effect.'"
  ],
  "change_summary": "The Round-1 Impact Statement text presenting stiff integration and fixed-step samplers as reasons for lower blend risk is gone. §1 and the Impact Statement now say fixed-step sampling is not a mitigation and cite both F.2 outcomes (logit coding lands on the blend, blow-up coding leaves it).",
  "residual_gap": {
    "text": "Criterion (b) asks §1 or the Impact Statement to say that the outcome depends on the parameterisation and the floating-point representation. Both name the coding (parameterisation) but not floating point. Only App. A.1 (l.810, 'a rounding effect') and F.2 mention it.",
    "residual_magnitude": "consider"
  },
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

Status by part: (a) and (c) are met, and (b) is half met.

### REV-S17 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S17",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: §1 l.078-088 'Such priors arise when a label that identifies each example is noised with a Gaussian of bandwidth h > 0 during training, as in noise augmentation of a conditioning signal (Ho et al., 2022) or our CIFAR-10 inpainting, whose label is the top half of the image. ... It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels'"
  ],
  "change_summary": "§1 names settings that fit (noise-augmented conditioning on a per-record signal, CIFAR-10 inpainting) and one that does not (class/text CFG with condition dropout). This fits within page 8.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

The optional CIFAR-10 B value is not given. It is optional, so its absence is not a gap. §1 l.143-144 says B "has no direct analogue for class or text conditioning".

### REV-S18 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S18",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: §1 l.145-149 'An exact midpoint is by construction never flagged by the ratio criterion of (ℓ2, δ)-extraction (Carlini et al., 2023), yet a copy descriptor flags the pixel average of two CIFAR-10 images as a copy of an endpoint for 97% of pairs (Appendix F.1).'",
    "text: App. F.1 l.3813 'The pixel average of a pair is itself a feature-space copy of its nearer endpoint for 97% of the pairs'"
  ],
  "change_summary": "§1 now contrasts the ratio criterion, which cannot flag an exact midpoint, with the SSCD descriptor, which flags pair averages as endpoint copies for 97% of pairs. The number matches F.1.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

The equivalence policy is applied to (a). The "so passing them is not evidence a blend is safe" inference is carried by the "yet" contrast rather than stated outright.

### REV-S21 (should_fix; verified_by R3)

```json
{
  "item_id": "REV-S21",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: App. F.1 l.3798-3803 'The analysis script of the original pass was not kept, so paperA_table9_offsupport_targets.py recomputes every quantity from the stored samples and each seed's own draw of 2000 training images alone, and Table 10 is its output. It reproduces all 30 fractions of the original pass exactly, and every stored per-sample distance ... to within 6×10−4 ... The original hull solver had stopped early for 63 of the 4608 samples; the exact one finds them up to 0.1 nearer the hull, and no entry of the table changes.'"
  ],
  "change_summary": "The old Table 9 (now Table 10) is regenerated with a kept script. The text states that all 30 near-target fractions match the original pass exactly and reports the size of the only discrepancy (hull distances for 63 samples), which changes no entry.",
  "verified_by": "R3",
  "applied_criterion": "precommitted"
}
```

---

## consider (no Phase-1 record; decision-inert)

### REV-S12 (consider; verified_by R2)

```json
{
  "item_id": "REV-S12",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: App. A.2 l.832-839 'Classical Hopfield networks also exhibit mixed-pattern (spurious) states ... (Amit et al., 1985). Dense associative memories ... (Krotov & Hopfield, 2016), and diffusion models ... connected to modern Hopfield energies by Ambrogioni (2024). The analogy with our sign rule is spectral rather than mechanism-level'"
  ],
  "change_summary": "App. A.2 adds Hopfield mixture states and diffusion-as-associative-memory references, and says the analogue is spectral, not mechanism-level.",
  "verified_by": "R2",
  "applied_criterion": "not_precommitted"
}
```

### REV-S14 (consider; verified_by R2)

```json
{
  "item_id": "REV-S14",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: §2 l.149-154 'Over strictly positive priors on the atoms this product-of-experts (Hinton, 2002) target is again a strictly positive prior, whose exact field ends on an atom almost surely (Theorem 5.1): our blends belong to the score-sum conjunction, not to the product, and arise because the conjunction does not sample its product target.'"
  ],
  "change_summary": "§2 adds the clause that the blend arises because the conjunction does not sample its (atomic) product target.",
  "verified_by": "R2",
  "applied_criterion": "not_precommitted"
}
```

### REV-S19 (consider; verified_by R3)

```json
{
  "item_id": "REV-S19",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: App. A.1 l.791-792 'a smoothed bootstrap whose source record M repeated queries recover to Euclidean error of order ρ√(d/M) (under label noise, after the queries are clustered by record)'"
  ],
  "change_summary": "The recovery rate is now stated in Euclidean norm, with the clustering step under label noise.",
  "verified_by": "R3",
  "applied_criterion": "not_precommitted"
}
```

### REV-S20 (consider; verified_by R3)

```json
{
  "item_id": "REV-S20",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "text: App. F.1 l.3819-3829 'The copy threshold. The threshold 0.5 was set for full-resolution photographs ... so we calibrate it on held-out images and sweep it (paperA_sscd_threshold.py). ... At the 99% quantile, 0.608, the copy share of the off-support samples is 0.560 ... Over the thresholds 0.3 to 0.95 the off-support copy share falls from 1.00 to 0'"
  ],
  "change_summary": "Adds a held-out calibration of the SSCD threshold (95%, 99% and 99.9% quantiles) and a threshold sweep.",
  "verified_by": "R3",
  "applied_criterion": "not_precommitted"
}
```

The new paragraph exposes an inconsistency in how the blend-like share is defined (NEW-4).

### REV-S22 (consider; verified_by EIC; DA-only source)

```json
{
  "item_id": "REV-S22",
  "verdict": "FULLY_ADDRESSED",
  "evidence_anchor": [
    "figure: Figure 1 caption, txt l.85-86 '(d) A CIFAR-10 pair and its midpoint, with a per-pair bandwidth giving B = 1 (Appendix F.2).'",
    "text: §7 l.428-432 'mutual nearest neighbours with no other image near their midpoint, each with a per-pair bandwidth giving B = 1; these illustrate the two-atom theorem in high dimension, not a realistic label-noise setting'"
  ],
  "change_summary": "Figure 1(d) and §7 now state the per-pair bandwidth with B = 1 and the pair selection, and say that the CIFAR-10 blends illustrate the theorem rather than a realistic setting.",
  "verified_by": "EIC",
  "applied_criterion": "not_precommitted"
}
```

---

## New issues (not traceable to any roadmap item). This set freezes at [EVIDENCE-COMMITTED].

```json
[
  {
    "new_issue_id": "NEW-1",
    "description": "§9 drops the 'two-atom' qualifier. It now says 'the conjunction blends exactly when w > wc (7)', which reads as an exact threshold for the conjunction in general. Elsewhere the paper says the matrix threshold is exact only for two atoms and symmetric configurations and only sufficient otherwise (Contribution 2, §5.4). The reference to (7) makes the two-atom reading recoverable, but the sentence as written overstates.",
    "location_anchor": "text: §9 l.430-432 'Mixtures, two-field combinations and bounded schedules only reweight; the conjunction blends exactly when w > wc (7)'",
    "severity": "minor",
    "found_by": "EIC",
    "confidence": 5,
    "competence_basis": "ICML SAC seat: consistency of headline claims across abstract, contributions and conclusion (card_eic).",
    "attribution": "regression",
    "attribution_evidence": "Original §9 (orig l.398-399) reads 'the two-atom conjunction blends exactly when w > wc (7)'; the qualifier is removed in the revision (main.tex l.1916 in the branch the ICML PDF prints).",
    "nearest_roadmap_item": "REV-S3",
    "non_match_rationale": "S3 governs the abstract and contribution list, which are now correctly qualified; this is a new overstatement in §9, outside S3's surfaces."
  },
  {
    "new_issue_id": "NEW-2",
    "description": "Contribution 2 adds 'in every training set (Thm. 5.3, Cor. C.13)' to the two-example threshold but drops Cor. C.13's hypotheses. C.13 holds at a tie whose nearest atoms are exactly the two examples (nn(z) = {a, b}) and for restricted log-odds ±B, 0. Without them the sentence claims the midpoint of any two training examples is reached exactly above wc in every training set.",
    "location_anchor": "text: Contribution 2, l.076-078 'For two training examples the conjunction gives their midpoint positive probability exactly above wc = 1/sinh2 B, in every training set (Thm. 5.3, Cor. C.13)'",
    "severity": "minor",
    "found_by": "R1",
    "confidence": 4,
    "competence_basis": "Methodology seat: correspondence between headline statements and theorem hypotheses (card_methodology).",
    "attribution": "regression",
    "attribution_evidence": "The original Contribution 1 (orig l.080-082) cites only Thm 5.3 and has no 'in every training set'; §5.5 of the revision states C.13 correctly ('at any two-atom tie (restricted log-odds ±B, 0)', l.362-363, with nn(z) = {a, b} at l.356-357).",
    "nearest_roadmap_item": "REV-S3",
    "non_match_rationale": "S3 concerns where the threshold is exact versus sufficient (two-atom/symmetric versus general), not the omission of the tie hypothesis from the two-atom statement."
  },
  {
    "new_issue_id": "NEW-3",
    "description": "App. A.1 says it 'expands the paragraph \"What this means in practice\" of Section 1', but §1 no longer has a paragraph of that name. It was replaced by 'What transfers to trained samplers'. A.1 also reuses the old name as its own heading, so the reader is sent to a paragraph that does not exist.",
    "location_anchor": "text: App. A.1 l.764-765 'the list below expands the paragraph “What this means in practice” of Section 1.'",
    "severity": "minor",
    "found_by": "EIC",
    "confidence": 5,
    "competence_basis": "ICML SAC seat: main-text/appendix cross-reference integrity (card_eic).",
    "attribution": "regression",
    "attribution_evidence": "In the original, §1 had 'What this means in practice.' (orig l.106), so the pointer was valid. In the revision, 'What this means' occurs only at txt l.1028 and l.1030 (both in A.1).",
    "nearest_roadmap_item": "REV-R2",
    "non_match_rationale": "R2's verdict concerns the content and consistency of the transfer passage; this is a dangling cross-reference created when the paragraph was renamed."
  },
  {
    "new_issue_id": "NEW-4",
    "description": "The SSCD 'blend-like' share is defined without its cosine-threshold condition, yet reported as threshold-dependent. §7 and App. F.1 define 0.170 as the share of off-support samples 'nearer in feature space to the pair's pixel average than to either endpoint'. The new calibration paragraph gives that same share as 0.082 and 0.077 at threshold 0.608, which is impossible under the stated definition. The script (paperA_sscd_threshold.py, shares()) counts (cos_mid > c) & (cos_mid > max endpoint cosine), so 0.170 is conditional on cosine > 0.5. The summary.json sweep gives 0.28 at c = 0.3. The main-text sentence inherits the incomplete definition.",
    "location_anchor": "text: App. F.1 l.3824-3825 'and the share nearer the pair's pixel average than either endpoint is 0.082 and 0.077' against l.3814-3815 'The share of samples that are nearer in feature space to the pair's pixel average than to either endpoint does: it is 0.170' and §7 l.405-406",
    "severity": "minor",
    "found_by": "R3",
    "confidence": 4,
    "competence_basis": "Perspective seat: copy-detection metrics and their thresholds (card_perspective); checked against results/paperA_sscd_threshold_20261206/summary.json.",
    "attribution": "regression",
    "attribution_evidence": "The 0.170 sentence with the threshold-free definition is in the original F.1 (orig txt l.5051-5053), but the threshold-dependent restatement (0.082/0.077) and the main-text use in §7 are new in the revision, which is where the contradiction appears.",
    "nearest_roadmap_item": "REV-S15",
    "non_match_rationale": "S15 asks for the 0.170 share in the main text and agreement with F.1, which holds numerically; the issue is the definition of the statistic, which S15 does not cover."
  }
]
```

---

## Dissents

None. Every must_fix and should_fix item was judged against its committed operationalization. The equivalence policy was applied visibly for R6 (Figure 3 and the Impact Statement), S2, S3 (abstract) and S18. That is not a change of criterion.

## Escalation exceptions

None. No issue falls in the research_integrity, ethics, safety, legal_compliance or fatal_validity classes with an original-side anchor.

---

## Tallies (for information; the decision is derived later)

| obligation class | FULLY_ADDRESSED | PARTIALLY_ADDRESSED | NOT_ADDRESSED | MADE_WORSE | CANNOT_VERIFY | total |
|---|---|---|---|---|---|---|
| must_fix | 7 (R1, R2, R3, R4, R5, R6, R7) | 0 | 0 | 0 | 0 | 7 |
| should_fix | 11 (S2, S3, S5, S6, S7, S9, S13, S15, S17, S18, S21) | 6 (S1, S4, S8, S10, S11, S16; all residuals → consider) | 0 | 0 | 0 | 17 |
| consider | 5 (S12, S14, S19, S20, S22) | 0 | 0 | 0 | 0 | 5 |

- **should_fix_addressed_rate** = |{FULLY, PARTIALLY}| / |should_fix| = 17/17 = **100%**. This is computed on the 2A verdicts; the final rate is computed post-2B.
- **No PARTIALLY_ADDRESSED item has a must_fix or should_fix residual.**
- **Page limit**: the main body ends on page 8 (§9 at l.438), so it is met.
- **New issues**: 4 in total.
  - Regressions: 4, all minor (NEW-1 to NEW-4).
  - Previously missed: 0.
  - Indeterminate: 0.
- **Rule matches on the 2A verdicts** (decision deferred):
  - No must_fix item is NOT_ADDRESSED or MADE_WORSE.
  - There are no critical or major new issues.
  - The open conditions are should_fix PARTIALLY items with consider residuals, plus minor regressions.

[EVIDENCE-COMMITTED]
