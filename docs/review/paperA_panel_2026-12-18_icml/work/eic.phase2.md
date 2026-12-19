# Journal-Fit Reviewer (EIC seat), Phase 2 review card

Contract reviewer_full/v2, dispatch role eic. My Phase 1 commitment (eic.phase1.md) is used as data. No helper notes were supplied. The supplementary material and the extended version were not opened, by the authors' choice.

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
trigger: "pointers into the appendices are frequent or imprecise enough that the reader loses the thread; a figure, table or caption needs rework before it can be read on its own"

Basis. The score is warn, not block. Every central result (Theorem 5.3, Theorem 5.4, Proposition 5.5, Corollary 5.6, Proposition 5.7) is stated in full in the main text with its assumptions. Theorems 5.1 and 5.2 appear as conclusions, but their settings are given, so a reader can tell what is proved. The objects the results use (the positive priors, the field v_p, nn(z), the candidate sets C and C′, profiles, Γ and B(p)) are defined in Sections 3 to 5. The order from question to results to evidence is sound, and Tables 1 and 2 and Figures 1 and 2 are legible in the PDF. The warn rests on W3 and W4: about sixty appendix pointers in eight pages, and one pointer that lands on a renumbered result. It also rests on W5: the caption of Figure 1 uses a symbol that the main text never defines. D5 has normal priority, and this seat is its only scorer.

### D6: venue_fit_and_contribution
score: warn
trigger: "the motivation for the studied regime or idealisation is thin, or rests on a hypothetical use with no evidence that the regime arises in practice; the link from the idealised object to trained models is argued but supported only by limited evidence or by evidence that holds under special conditions; the main text makes the case for novelty and significance but leaves an important part of it, such as the detailed comparison with the closest work, to the appendices"

Basis. The score is warn, not block and not fatal.
- Scope. The paper asks a machine-learning question about memorisation, guidance and composition and draws consequences for generative modelling.
- Novelty. Contribution 3 and Section 2 state the delta over Jiang & Ma (2026) and Liu & Zuazua (2026, version 2) (S2). One attribution sits only in the appendix (W6). I found no result presented as new that the paper does not credit somewhere.
- Claims. The abstract, the contribution list and the conclusion keep the qualifiers deterministic flow, t → 1 and positive priors, and they report the network gap (S1). None of them claims more than the body proves.
- Significance. Section 1 argues it ("What the answer changes"), so the block condition on unargued consequences does not fire. Three warn conditions do:
  - the regime behind the headline blend results has no documented use (W1);
  - the evidence that trained samplers behave like the exact field holds only under special conditions (W2);
  - part of the case for novelty and relevance sits in App. A.1, App. C.1 with Table 8, and the Impact Statement (W6, W7).
- Admissibility. The main body ends on p. 8. The author block and the PDF metadata are anonymous. An Impact Statement and an AI use statement come before the references. I found no breach of the desk-rejection rules I checked in the ICML 2027 call and author instructions. This is a desk check, not a claim of conformance.

W1 and W2 are Major findings, and they drive my signal of major revision. The dimension stays at warn because the motivation and the link to trained models exist but are thin, which is the warn condition I committed to in Phase 1.

## Review Body

### Reviewer Identity
Senior Area Chair for the ICML 2027 main track. I work on the theory of generative models, in particular the mathematical analysis of diffusion and flow-based samplers. I judge theory papers by whether their results change what the ICML readership can claim. I did not check proofs or rerun numerics. Those belong to other seats.

### Overall Recommendation
Major Revision. The mathematics may well be sound, but that is outside my remit. The case that these results matter to ICML readers, and the way the 8-page body carries that case, both need substantial work. In conference terms the paper is borderline as submitted. The final decision belongs to the synthesizer.

### Confidence Score
4. Venue fit, originality against the cited closest work, significance and structure are within my competence. Proof correctness and numerical protocols are outside what I checked.

### Calibration Status
`NOT_CALIBRATED`

This is a seat report. The final panel topology is not known at this stage, and no calibration profile is applied.

### Criterion-Bound Judgements
No formal venue criteria were bound for this panel (criteria_binding_unavailable). The rows below judge against the sprint contract and my Phase 1 triggers, not against formal ICML criteria. They are not totalled or mapped to the recommendation.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D6: originality (delta over closest prior analyses) | Sprint contract reviewer_full/v2, D6; Phase 1 triggers of this seat | MEETS | S2; W6 | Contribution 3 and Section 2 separate the known fixed-w two-law case from the new results. One overlap is acknowledged only in App. C.1. | I read the arXiv abstracts of Liu & Zuazua (v2) and Jiang & Ma, not their full proofs. Faithfulness of the account of prior work is D2's question. | no: not the basis of the warn |
| D6: significance and motivation of the regime | Sprint contract D6; Phase 1 warn trigger | PARTLY_MEETS | W1; W2; W7 | Significance is argued for theorists. For practice it rests on a regime with no documented use and on transfer evidence under oracle conditions. | The weight of significance is an editorial judgement. | yes: basis of the D6 warn |
| D6: scope and claim calibration | Sprint contract D6; Phase 1 block trigger on broadened claims | MEETS | S1; S5 | The question is in the venue's scope. The abstract, contributions and conclusion keep the body's limits and regimes. | none identified | no |
| D6: admissibility under hard submission rules | ICML 2027 call for papers and author instructions on icml.cc, read 2026-12-18 | NOT_ASSESSED | — | Desk check only: the body ends on p. 8, authorship is anonymised, and the required statements are present. No breach found. | No formal criteria are bound, so this is not a conformance certification. | no |
| D5: writing and structure | Sprint contract D5; Phase 1 warn trigger | PARTLY_MEETS | W3; W4; W5; S4; S6 | The central chain can be followed from the main text. Pointer density, one renumbered result and undefined figure notation break the reading. | Density judged for a core ICML theory reader. Accessibility for outsiders is D4's question. | yes: basis of the D5 warn |
| Formal ICML 2027 reviewing criteria | none resolved | NOT_ASSESSED | — | No criteria binding was resolved, so no claim of conformance is made. | — | no |

### Summary Assessment
The submission asks which sampling interventions move the endpoints of the deterministic flow of the exact conditional flow-matching field off a finite training set. The interventions are label noise, label averaging, classifier-free guidance with fixed or time-varying weights, affine combinations of fields, the conjunction of compositional generation, and negative prompts.

With strictly positive priors on a common support, the paper proves four things:
- positive mixtures, fixed two-field combinations and bounded nonnegative guidance schedules of bounded variation only reweight the atoms;
- among constant-coefficient combinations, leaving the training set needs three or more fields with an intermediate one subtracted (Proposition 5.5);
- the two-condition conjunction blends a tied pair exactly above wc = 1/sinh²B in every training set (Theorem 5.3, Corollary 5.6);
- a spectral test decides blends at hyperbolic profiles in any dimension (Theorem 5.4).

The question fits ICML. The delta over Jiang & Ma (2026) and Liu & Zuazua (2026) is stated in the main text, and the claims keep their qualifiers.

My main concern is significance. The blend results need positive priors composed across records, which by the authors' own account no deployed pipeline produces. Trained networks reproduce blends in more than one seed only with an oracle input centred at a known tie.

The body is also very dense. It has about sixty appendix pointers, and the hard-conditioning results, which cover the deployed regime, appear only in the appendix. Overall this is a careful theory contribution whose case for mattering to ICML readers needs substantial strengthening.

### Strengths
1. **S1: Claims are scoped exactly as the body proves them.** The abstract, the contribution list, the Limitations and the Conclusion all carry the qualifiers deterministic flow, t → 1 at fixed h and positive priors. They also state that the networks miss the blends. Section 8 lists the uncovered cases precisely. This makes the paper easy to judge, and it is rarer than it should be.
   **Evidence Anchor**: text: §9 Conclusion, p. 8 — "It all concerns the deterministic exact flow, not a network."
2. **S2: The main text states the delta over the closest work.** Contribution 3 and Section 2 state what already follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2): atomic endpoints for fixed w ≥ 0 between two laws. They also name what is new.
   **Evidence Anchor**: text: Contribution 3, p. 2 — "new are positive mixtures, not fields of a mixed prior, and nonnegative schedules of bounded variation with jumps or slow approach"
3. **S3: The results are sharp and structural.** The sign rule (Proposition 5.5) and the closed-form threshold wc = 1/sinh²B, exact in every finite training set and dimension (Corollary 5.6), give a structural answer rather than a bound. The spectral criterion (Theorem 5.4) covers general configurations. Figure 2(b) shows the exact-flow computations collapsing onto the near-threshold law.
   **Evidence Anchor**: equation: Eq. (7), p. 5, with Corollary 5.6, p. 7 — wc = 1/sinh²B
4. **S4: The proofs have a readable structure.** One two-step template (S1, convergence; S2, null off-support basins) organises every result of Section 5. Each result uses a Setting/Conclusion format, is followed by a proof idea, and names the appendix that holds its proof.
   **Evidence Anchor**: text: §5, p. 4 — "All results of this section follow one two-step template, proved once in Appendix C.3."
5. **S5: The question is well posed and central to the venue.** Memorisation, classifier-free guidance and compositional generation are core ICML topics. Separating the regression target from the fit is a clean way to ask which interventions can move a sampler off its data.
   **Evidence Anchor**: text: §1, p. 1 — "We ask a question about the regression target, not about a trained model"
6. **S6: Table 1 and Figure 1 map the landscape.** Table 1 sets each intervention against three regimes and marks the uncovered cells, so a reader sees at once what is proved, what is cited and what is open. Figure 1 shows the atom-versus-blend dichotomy on one geometry.
   **Evidence Anchor**: table: Table 1, p. 3 — endpoints of the exact flow under positive priors, hard identifying labels and hard shared labels

### Weaknesses
Each weakness has its own subsection below, in order of decision impact.

### W1: The blend results hold in a regime with no documented use
The headline new results are the sign rule (Proposition 5.5), the exact threshold (Theorem 5.3, Corollary 5.6) and the spectral test (Theorem 5.4). They hold only when every combined field has a strictly positive prior on a common finite support. In practice that means Gaussian label noise on labels that identify each example, followed by averaging, guidance or composition across records.

The paper states plainly that no deployed pipeline does this, and that the log-odds that set the thresholds "have no measured deployed value". The Conclusion repeats it: "These blend results need strictly positive priors, which no known deployed pipeline produces." In the regime where composition is actually deployed, hard conditioning on shared class or text labels, the paper has only a local result in the appendix (Theorem B.7) and nothing for three or more fields.

An ICML reader therefore gets a precise answer about a configuration that no one is known to run. Theorists still gain the sign rule as a structural fact, but the practical consequences in "What the answer changes" ("For guidance and composition: …") remain hypothetical.

Minimum fix:
- Bring the paper's strongest evidence that priors with h > 0 occur into Section 1: the Gaussian text-embedding-noise arm of Somepalli et al. (2023a) and the latent-diffusion change of variables, now in App. A.1 and the Impact Statement.
- Say which results that evidence supports (reweighting) and which it does not (blends).
- Either describe a concrete setting where noised per-record conditioning would be composed, or reframe the blend results as a property of the regression target rather than a prediction about deployed samplers, and say so in the abstract.

Stronger option: move the shared-label hard-conditioning analysis into the main text and extend it to a global or three-field statement. That would place the headline in the deployed regime.

**Severity**: Major
**Evidence Anchor**: text: §1, p. 1 — "we know of no deployed pipeline that then averages, guides or composes such labels across records"
**Confidence**: 4. Editorial judgement of significance against ICML theory-track norms, within my competence.

### W2: The evidence that trained samplers follow the exact field is narrow and mostly negative
Section 7 and Table 2 report the following:
- standard velocity networks miss the blend at every guidance strength;
- data predictors reproduce a blend in more than one seed only with the oracle input asinh(tx/ε²) centred at a tie known in advance, and not in every seed even then;
- the blend experiments use two MLP types in d ≤ 2 with three to five seeds;
- the CIFAR-10 label-noise networks do not follow the label-noise reference;
- text-conditioned samplers are untested.

Proposition D.1 adds that a regular learned field has an atomless endpoint law, so the atom-versus-blend dichotomy does not survive regular approximation.

The paper is candid about this: "Little of it transfers, which we report as a scope result and a limitation, not as a contribution". But its practical consequences, such as composition thresholds and where copy-share reductions come from, assume that the exact field tells us something about trained samplers near ties. The only evidence for that holds under oracle conditions.

Minimum fix: say in Sections 1 and 6 what the exact-field results predict for a regular learned field at a finite cutoff, for example the mass within δ of a blend that Table 2 measures, and limit the practical claims to that.

Stronger options, either of which would raise the significance materially:
- a compositional experiment with a conditioned image or text model trained to memorise a small dataset, measuring the mass near the midpoints of tied pairs below and above wc;
- a bound on near-blend mass for learned fields whose spatial Lipschitz constant scales as ε⁻², the scaling Section 6 identifies.

**Severity**: Major
**Evidence Anchor**: table: Table 2, p. 8 — columns "velocity", "data" and "data, oracle" against "exact"
**Confidence**: 4. I read Table 2, Section 7 and App. F.2 as reported and did not rerun anything.

### W3: The 8-page body leans on the appendix enough to break the reading
I counted about sixty pointers to appendix sections, results, tables and figures in the eight pages: 27 section pointers, 22 appendix-numbered results, 11 appendix tables and one appendix figure. Several of them matter:
- Theorems 5.1 and 5.2 appear only as conclusions; the full statements are in App. A.3.
- Table 1 cites Theorem 5.2(b′), which only the appendix states.
- The operative hard-conditioning results, Theorems B.5 and B.7, appear only in the appendix. They cover the regime closest to practice and, for shared labels, back a sentence of the abstract.
- Section 7 summarises its evidence mostly by pointing to Tables 7, 9, 20 and 21.
- The paragraph "What the answer changes" points to Table 9, Section 7, App. F.2, Section 8, Theorems B.5 and B.7, and Theorem 5.4 within a few lines.

The central chain from Theorem 5.3 through Theorem 5.4 and Proposition 5.5 to Corollary 5.6 can be read on its own. So this is a problem of clarity and followability, not of missing results.

Fix:
- State Theorems B.5 and B.7(c) informally in Section 5.5.
- Keep the key numbers in Section 7 rather than only table pointers.
- Leave at most one appendix pointer per paragraph where the reader need not follow it.
- Fold the detail of "What the answer changes" into Table 1 or a short list.

**Severity**: Minor
**Evidence Anchor**: text: §1, p. 2 and §5.1, p. 4 — "under hard conditioning the operative results are Theorems B.5 and B.7" and "Theorems 5.1 and 5.2 are stated in full in Appendix A.3 with their numbers; we state their conclusions."
**Confidence**: 4. Pointer count by script over pp. 1–8. Followability is judged for a core ICML theory reader.

### W4: Proposition 5.7 is renumbered as Proposition C.8 in the appendix
In the main text, Proposition 5.7 (negative prompts) sends the reader to Appendix C.8 for its proof. There the result is titled Proposition C.8, and Tables 4 and 6 and the numerical appendix cite it as "Prop. C.8". The appendix overview says that each main-text result "is restated, with its original number, before the proof of its first part". A reader looking for Proposition 5.7 does not find it under that number.

Fix: restate the result as Proposition 5.7 in Appendix C.8 and update Tables 4 and 6 and the later citations.

**Severity**: Minor
**Evidence Anchor**: text: Appendix C.8, p. 65, against the overview on p. 14 — "Proposition C.8 (Negative prompts blend on one bounded interval of scales)" and "is restated, with its original number, before the proof of its first part"
**Confidence**: 5. A mechanical check of the numbering in the text.

### W5: Notation is used before it is defined
Figure 1 on p. 2 uses v̄ in panel (c) and in its caption. The main text never defines that symbol: Theorem 5.4(d) speaks of "the guided label average" and of M_av. The caption also gives one w for panels (b) and (c) as a multiple of a threshold that belongs only to the field of panel (c).

Contribution 2 on p. 2 uses "nondegenerate profile" and "the central profile ξ = 0" four pages before profiles and ξ are defined in Section 5.4. The last paragraph of the introduction on p. 3 relies on "a face condition" before Theorem 5.4(c) states it.

Fix:
- Define v̄ in the caption, as the average of the conditional fields.
- Say there that wc is the threshold of the field in panel (c).
- Phrase Contribution 2 and the introduction without ξ and faces, or define them on first use.

**Severity**: Minor
**Evidence Anchor**: figure: Figure 1, panel (c) and caption, p. 2 — "w = 2.32 = 2wc for the guided average v̄ (Theorem 5.4(d))"
**Confidence**: 5. A mechanical check of first use against definition in pp. 1–8.

### W6: An overlap with Liu & Zuazua (2026) is acknowledged only in the appendix
Theorem 5.2(b) covers guidance under hard conditioning at an identifying label with fixed w ≥ 0, where every trajectory goes to the labelled atom. Section 5.2 states it, and Table 1 credits it to "Thm. 5.2(b, b′)". Neither place says that, for fixed w > 0, this convergence also follows from Theorem 2.5 and Corollary 3.7 of Liu & Zuazua; only App. C.1 on p. 37 says so. The detailed comparison with prior endpoint claims (Table 8) is also appendix-only.

The contribution list does not claim part (b) as new, so this is a matter of placement, not misattribution. But a reader of the main text cannot see the overlap.

Fix: add one clause after Theorem 5.2(b) and a "cf. Liu & Zuazua (2026)" in the Table 1 cell. Consider a three-row version of Table 8 in Section 2.

**Severity**: Minor
**Evidence Anchor**: text: Appendix C.1, p. 37 — "the convergence of every trajectory to the labelled atom in Theorem 5.2(b) also follows from their Theorem 2.5 and Corollary 3.7"
**Confidence**: 4. I verified the placement in the text; I did not check Liu & Zuazua's theorems beyond their arXiv abstract.

### W7: The Impact Statement carries technical argument that the body lacks
The Impact Statement takes about a column and a quarter of p. 9. It contains:
- the latent-diffusion change of variables;
- the claim that the result covers the Gaussian text-embedding-noise arm of Somepalli et al. (2023a);
- one-query exposure probabilities for the adversary of Carlini et al. (median 0.93 at h = 4, 0.15 at h = 6);
- the odd-cycle reconstruction by blends;
- the fixed-step RK4 positive control.

These points are backed in App. A.1, but none appears in the 8-page body, and several of them are the paper's best argument for practical relevance (W1). The call places no limit on what the statement may contain, so this is not an admissibility problem. Still, a reviewer who reads only the body misses this argument, and the statement reads as overflow.

Fix: move the bridge to deployed pipelines into Section 1 or Section 6, and keep the Impact Statement to its broader consequences.

**Severity**: Minor
**Evidence Anchor**: text: Impact Statement, p. 9 — "For latent diffusion this holds through a change of variables, for the latent codes of the training images and for deterministic samplers"
**Confidence**: 4. I checked the statement against the ICML 2027 call and author instructions and against App. A.1.

### Detailed Comments

#### Journal Fit
Topically, the paper sits in the core of the ICML main track: the theory of generative models, memorisation against generalisation, guidance and composition. In the checks I made, the format respects the hard rules of the call:
- the body ends on p. 8 with Section 9;
- the AI use statement and the Impact Statement come before the references;
- the author block and the PDF metadata are anonymous.

The architecture is closer to a journal article compressed into conference format: an 8-page body over an appendix of about eighty pages with nineteen tables. ICML allows this, but reviewers are not obliged to read appendices, so the body has to carry the case (W3, W7). If the authors cannot make the body self-sufficient, a journal such as JMLR or TMLR would host the hard-conditioning results and the bridge to practice in the main text.

#### Originality
The delta is explicit. Liu & Zuazua (2026, version 2) prove that every trajectory of a fixed combination of two finite atomic laws converges and leave open which limits are reached. With the cutoff density of Jiang & Ma (2026), this gives atomic endpoints at fixed w ≥ 0. The paper says so in Contribution 3 and Section 2.

New, as the paper presents it: positive mixtures over any measure on positive priors, bounded-variation schedules with jumps or slow approach, the three-field sign rule, the exact threshold in every training set, the spectral criterion and the negative-prompt interval.

The arXiv abstracts I checked agree with the paper's account. Liu & Zuazua describe convergence to finitely many equilibria with no statement on which ones carry positive probability. Jiang & Ma treat the analytic distribution of two-distribution guidance and schedule design. Whether each item is more than a direct corollary is for the domain seat. As an editor I see a credible and non-trivial delta, with one attribution placed only in the appendix (W6).

#### Significance
For theorists the paper argues a clean message. Under the exact field, label noise, averaging and guidance schedules keep the endpoint law on the training set, and only signed combinations of three or more fields can leave it, at a computable threshold. The Raya & Ambrogioni and Biroli et al. symmetry-breaking picture is reversed by a signed three-field combination, which, as far as I know, is new.

For practitioners the case is thin (W1, W2). The regime behind the blends is not known to occur, the threshold depends on a B the authors cannot estimate for class or text conditioning, and trained networks do not reach blends without oracle input. The paper's best practical bridge is outside the body (W7).

#### Structural Coherence
The order is logical: question, setting, exact reference, interventions that keep the atoms, composition that leaves them, spectral criterion, sign rule, threshold, negative prompts, what a learned field needs, numerics, limitations, conclusion. The three contributions map onto Proposition 5.5, Theorems 5.3 and 5.4 with Corollary 5.6, and Theorems 5.1 and 5.2. I found no over-promising: the network gap is stated in the abstract, in Section 1, in Section 8 and in the Conclusion.

#### Title & Abstract
The question-form title names the object (the exact conditional flow) and the outcome (the training set), which sets the scope correctly. The abstract is precise and keeps every qualifier. It defines a blend and gives the threshold.

It never says why the answer matters, though. Its last sentence reports that the networks miss the blends and leaves the reader there. One sentence on the consequence for memorisation theory, or on what the result rules out for guidance and averaging, would help (see W1).

#### Conclusion
The Conclusion is one paragraph. It restates the results with their qualifiers and answers the question posed in the title. It repeats the deployment caveat but gives no direction. A sentence on what evidence would establish practical relevance, for example compositional samplers trained on memorised data, would close the loop that W1 and W2 open.

### Questions for Authors
1. Is there a published or plausible pipeline in which strictly positive priors over a common support are composed, guided against each other, or used with negative prompts across records? One example would be the Gaussian text-embedding-noise arm of Somepalli et al. (2023a) combined with a conjunction or a negative prompt on training captions. If so, can B be estimated for it?
2. For a regular learned field, which by Proposition D.1 has an atomless endpoint law, what does the theory predict at a finite cutoff? Is there a statement about the mass within δ of a blend above wc that holds for fields whose spatial Lipschitz constant scales as ε⁻²?
3. Theorem B.7 gives a local result for the shared-label conjunction, the deployed regime. Is a global statement for w > 0, or a statement for three or more fields, within reach? Could the main text state Theorems B.5 and B.7(c)?
4. The supplementary material reports an incomplete learned-composition grid in d = 8 and d = 32 "as an anecdote, not as evidence". What would it take to turn that grid into evidence?
5. Should Proposition C.8 be read as Proposition 5.7, or is it a different, fuller statement? If different, how does it relate to the main-text proposition?

### Minor Issues
- Notation overloads in the main text: D is the training set in Section 3 and D = Cu − Cav in Theorem 5.4(d). F is the profile function in (8) and (13) and a face in Theorem 5.4(c). C is the candidate set in (4) and also appears in Cav and Cu.
- References are inconsistently formatted. Some NeurIPS entries carry "(NeurIPS)" and some do not (Karras et al., 2022; Krotov & Hopfield, 2016; Lu et al., 2022; Kynkäänniemi et al., 2024). Volume numbers appear in some entries only, and some entries give an arXiv number while others give a URL.
- The appendix names internal analysis scripts and result folders, for example files prefixed "paperA_" and dated result directories. This does not reveal identity, but neutral names would read better in a submission.
- Section 7 opens with "where they can fail they agree with the theorems". Saying which computations can fail, and how, would make that sentence informative on its own.
