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
trigger: "the main-text to appendix balance makes verification harder than it should be"

### D6: venue_fit_and_contribution
score: warn
trigger: "its significance for the venue audience is under-argued"

## Review Body

### Journal-Fit Review Report

Reviewer role: Journal-Fit Reviewer (seat `eic`). Identity: Senior Area Chair for ICLR (generative models and learning theory track), calibrated to theory papers about the exact empirical minimiser rather than trained models. Target: ICLR 2027 main track, full research paper, judged against the venue's general standards (soundness, presentation, significance, originality, reproducibility) and its 9-page main-text limit. No formal venue criteria were bound for this run, so nothing below claims conformance with formal venue criteria.

Overall recommendation (signal for the synthesizer only): Major Revision. In ICLR terms the paper as submitted is borderline. The mathematics is a real and clearly scoped contribution. The case for why ICLR readers should care, and how readable the 9-page body is on its own, both fall short.

Confidence: 4 (high). The topic is within my area. By configuration I did not check proof details (Lemma C.3, the Lyapunov–Perron step) or the numerical-integration choices.

Calibration Status: `NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D6 originality | contract D6; card focus 2 | MEETS | `equation: Eq. (13)`; `text: §1 l.95-96 "this follows from Jiang & Ma (2026) with Liu & Zuazua (2026)"` | Thms 5.3, 5.4 and Prop 5.5 are new. The reweighting half is partly derivable from prior work, and the authors say so. | I took the authors' positioning against 2026 preprints as given; the domain seat checks it. | yes, it supports fit |
| D6 significance for ICLR readers | contract D6; card focus 1 | PARTLY_MEETS | `text: §1 l.110 "do not estimate B for any deployed sampler"` | The object studied is one that no trained or deployed sampler reaches in the paper's own experiments, and the practical bridge is left open. | This is a judgement about community interest, not about correctness. | yes, it drives the warn |
| D6 proportionate framing | card "particularly care about" | PARTLY_MEETS | `text: §1 l.51 "Composition is where the exact field leaves its training set"` | The abstract and conclusion state the scope qualifiers; the contribution heading does not. | The issue is minor once the qualifiers are present everywhere. | no, it is minor |
| D5 main-text sufficiency | contract D5; card focus 3 | PARTLY_MEETS | `text: Appendix A l.794 "This appendix holds discussion, figures and tables that the conference version moves out of the main"` | Statements are self-contained, but the mechanism figure, the main empirical figure, the proof ideas for Thm 5.4 and most of the evidence for Section 7 sit in the appendix. | A theory paper is expected to defer its proofs; my concern is intuition and evidence, not proofs. | yes, it drives the warn |
| D5 format conformance | contract D5 | MEETS | `text: §9 "Whether trained compositional samplers come near these blends is open."` | The main text ends on page 9. The ethics, AI-use and reproducibility statements follow it. | Exact ICLR 2027 rules and dates were not available to me. | no |

These judgements are not totalled or mapped mechanically to the recommendation.

### Summary Assessment

The paper asks which modifications of the exact conditional flow-matching field (label noise, field mixtures, classifier-free guidance with fixed or scheduled strength, signed combinations, compositional conjunction) move its endpoint law off the finite training set. The assumptions are strictly positive priors on a common finite support, i.e. Gaussian label noise (h > 0). Mixtures, any two-field affine combination and bounded nonnegative guidance schedules of bounded variation only reweight the atoms. The score-sum conjunction, a signed combination of three fields, gives the midpoint of two examples positive probability exactly when w > 1/sinh²B (Thm 5.3). In any dimension a spectral criterion at hyperbolic profiles decides the question (Thm 5.4), and at a two-atom tie a subtracted intermediate field is necessary (Prop 5.5).

As a piece of theory, the paper is careful and unusually honest about scope. It credits the fixed-strength half of Contribution 3 to Jiang & Ma (2026) with Liu & Zuazua (2026). It states that hard conditioning, the regime in which CFG is trained, is excluded, and it reports that its own trained velocity networks miss the blends.

The central weakness from a journal-fit standpoint is significance for ICLR readers. Every positive result concerns an object that the paper's trained networks do not reach and that Prop D.1 shows regular networks cannot reach in the atomic sense. The blend basins need stiff integrators that deployed samplers do not use, and no deployed sampler's B is estimated. The second weakness is that the 9-page body is very dense and leans on a 60-page appendix for its intuition and evidence.

I signal Major Revision. The mathematical core is sufficient for a main-conference theory paper if the significance case and the main-text exposition are strengthened.

### S1: Candid and precise positioning against the closest 2026 work

The paper states exactly which part of its reweighting results follows from prior work. It names what is new (arbitrary mixing measures, bounded-variation schedules, three-field conjunction) and gives the deduction from the prior work in Appendix C.1. This makes the novelty claim easy to audit and pre-empts a common ICLR reviewer objection.
**Evidence Anchor**: `text: §1 l.95-96 "this follows from Jiang & Ma (2026) with Liu & Zuazua (2026)"`

### S2: A clear, reader-friendly map of interventions

Table 1 together with Figure 1 gives a one-glance taxonomy of the interventions and their endpoint support, with the theorem that settles each row. For an ICLR reader this is the most valuable artefact in the main text.
**Evidence Anchor**: `table: Table 1 (main text, p. 2)`

### S3: A sharp, closed-form positive result

The exact threshold wc = 1/sinh²B for the two-atom conjunction is a crisp, memorable statement. The main text gives the slope intuition for it in two lines (sech²B against 1). Persistence under perturbation, Thm 5.3(c), keeps it from being a knife-edge artefact of symmetry.
**Evidence Anchor**: `equation: Eq. (13)`

### S4: A recipe-level sign rule

Prop 5.5 turns the spectral machinery into a rule practitioners can read: a blend at a two-atom tie needs a subtracted intermediate field. Table 6 then classifies common prompting recipes, including negative prompting by substitution, under that rule. This is the paper's most direct bridge from theory to sampler design.
**Evidence Anchor**: `text: §5.5 l.420 "A blend of two examples thus needs a subtracted intermediate field"`

### S5: Honest reporting of negative learned-network results

Table 2 reports that standard velocity networks place no mass at the blends. It shows that recovery needs an input centred at a tie known in advance, and the paper does not overclaim from this.
**Evidence Anchor**: `table: Table 2 (main text, p. 9)`

### S6: Strong reproducibility affordances

The reproducibility statement maps every figure and table to named scripts in the anonymised supplement, and the appendix names the result directories.
**Evidence Anchor**: `text: Reproducibility Statement l.512 "All numbers are produced by code in the supplementary material"`

### W1: Significance for ICLR readers is under-argued

**Problem**: The paper's own framing places every positive result on an object that trained samplers do not reach. Its velocity networks miss the blends, and Prop D.1 shows that regular networks have atomless endpoint laws. The blend basins needed stiff integrators, while fixed-step schemes leave the attracting tie. B is not estimated for any deployed sampler. The "What this means in practice" paragraph is therefore mostly a list of what does not follow. The one concrete hook, recovering a record from a midpoint as aj = 2z − ai, is stated without any setting in which the midpoint is actually produced.
**Evidence Anchor**: `text: §1 l.110 "do not estimate B for any deployed sampler"`
**Why it matters**: An ICLR area chair will ask whether this is a lasting insight or a niche fact about an idealised minimiser. The paper's stated audience is "theorists of memorisation and auditors who can evaluate the exact field". That audience is real but narrow, and the paper does not argue why the reweighting/blend dichotomy should change how the community thinks about guidance or composition in trained models.
**Suggestion**: Add one quantitative bridge in the main text. One option is to estimate B for the conditions of a real conditional model (e.g. class-conditional CIFAR-10 with the paper's own composition) and show where typical guidance strengths sit relative to wc. Another is to show the exact-field blend for a realistic pair of real labels rather than a constructed label average. Alternatively, reframe the contribution explicitly as a structural result about the regression target (which interventions change what the network is asked to fit) and argue why that target matters for inductive-bias accounts of generalisation, citing the Kadkhodaie and Kamb & Ganguli line.
**Severity**: Major
**Confidence**: 4 (core expertise: significance judgements for ICLR generative-model theory)

### W2: The headline label of Contribution 1 omits its scope

**Problem**: The bold claim "Composition is where the exact field leaves its training set" holds only within the paper's map, which assumes positive priors on a common finite support. Score smoothing and locality are excluded. Under hard conditioning (h = 0), the CFG training regime, a plain average of two fields already blends (Eq. 11), so in that regime composition is not where the support changes. The abstract and conclusion carry the qualifiers; the contribution heading does not.
**Evidence Anchor**: `text: §1 l.51 "Composition is where the exact field leaves its training set"`
**Why it matters**: The headline is the sentence readers and reviewers quote, and without its qualifier it reads as a general claim about trained compositional samplers.
**Suggestion**: Attach the qualifier to the heading, e.g. "With positive priors, composition is the only intervention in this map that leaves the training set". Keep the same wording in the conclusion.
**Severity**: Minor
**Confidence**: 4 (core expertise: framing assessment)

### W3: The main text relies on the appendix for intuition and evidence

**Problem**: The theorem statements are self-contained. Almost everything that helps a reader believe and use them is in the appendix:
- the mechanism figure for why subtracting the unconditional field makes the tie attracting (Figure 3);
- the empirical hero figure (Figure 2);
- the eigenvalue picture for Thm 5.4 (Figure 4);
- the sign-rule table (Table 6);
- the threshold-scaling figure (Figure 9);
- the spectral and stress-test tables (Tables 7, 13, 16);
- the counterexample showing that opposing preferences do not suffice (Appendix A.3).

Section 7 is three short paragraphs of pointers. Thm 5.4, arguably the most general result, has no proof idea in the main text beyond the shared (S1)/(S2) template.
**Evidence Anchor**: `text: Appendix A l.794 "This appendix holds discussion, figures and tables that the conference version moves out of the main"`
**Why it matters**: ICLR reviewers are not obliged to read appendices. A reviewer reading only the 9 pages can check Thm 5.3 (via the slope argument) and Prop 5.5(a) (via the stated F′ identity). For Thm 5.4 and for the empirical support, they must take the paper on trust.
**Suggestion**: Bring Figure 3 (or a compact version) and a 4–6 line proof idea for Thm 5.4 into the main text: blow-up coordinates, the profile ODE, and the Lyapunov–Perron graph giving an open basin at a sink. Make room by shortening Sections 5.1–5.2 to statements plus one sentence each (see W5), and by moving the Table 1 rows for endpoint noise and hard-conditioning averages into a footnote.
**Severity**: Major
**Confidence**: 4 (core expertise: ICLR presentation norms for theory papers)

### W4: Dense notation, including an overloaded symbol B

**Problem**: The symbol B means three things in the main text:
- u0ℓ/h² in Thm 5.3;
- the restricted log-odds B(p) in Eq. (18);
- informally, "the confidence B of each condition".

Within a few lines the reader also meets C and C′, circumcentres, profiles, hyperbolicity, tilted priors and the τ time. The abstract stacks several qualifiers into each sentence, which makes it hard to parse on first reading.
**Evidence Anchor**: `equation: Eq. (18) compared with the Thm 5.3 setting B = u0 ℓ/h²`
**Why it matters**: Density raises the cost of the first read, which at ICLR often decides the score.
**Suggestion**: State once that B in Thm 5.3 equals B(p) of the favouring prior. Add a small notation box or a one-line glossary in Section 3. Split the abstract into three plain sentences: setting; what reweights; what blends and at which threshold.
**Severity**: Minor
**Confidence**: 3 (applying general presentation standards)

### W5: Main-text space goes to the partly derivable half

**Problem**: Sections 5.1–5.2 take about 1.5 pages for results whose fixed-strength core follows from prior work, while the genuinely new composition results get compressed proofs and no figures. Table 1 gives both halves equal billing.
**Evidence Anchor**: `text: §5.2 heading "GUIDANCE AND ANY TWO FIELDS KEEP THE ATOMS"`
**Why it matters**: Space allocation signals what the paper claims as its contribution, and the current allocation invites the objection that the paper is mainly an extension of convergence results.
**Suggestion**: Compress Thms 5.1–5.2 into one theorem with parts. Move parts (d)–(e) of Thm 5.1 and the hard-conditioning part of 5.2 into a remark. Use the freed space for W3.
**Severity**: Minor
**Confidence**: 3 (editorial judgement on balance)

### W6: The learned-network evidence is reported as incomplete

**Problem**: The learned composition runs are limited to d ≤ 2 with three to five seeds. In d = 8 and 32 only part of the planned runs finished, and the paper reports this in its Limitations section. This is honest, but it signals unfinished work to an ICLR reviewer.
**Evidence Anchor**: `text: §8 l.471 "of 27 runs in d = 8 and 32 finished"`
**Why it matters**: Unfinished experiments in a main-text limitation lower reviewer confidence beyond their evidential weight. They are only a negative check, but they read as a loose end.
**Suggestion**: Either complete the d = 8/32 grid or drop it from the paper and keep the d ≤ 2 negative check. Methodological adequacy is for the methodology seat.
**Severity**: Minor
**Confidence**: 3 (fit perspective only; methodology seat owns adequacy)

### W7: Submission timeline and venue conventions need confirming

**Problem**: The build carries the ICLR 2027 review header. The appendix cites result directories dated 25 November 2026. In past cycles the ICLR full-paper deadline fell in late September or early October. So either this is a revision during the discussion period, or the paper targets a later cycle. The impact statement is titled "Broader Impact Statement", whereas ICLR's convention is an optional ethics statement.
**Evidence Anchor**: `text: Appendix F l.3868 "cifar_offatom_midpoints_20261125/"`
**Why it matters**: A discussion-period revision is normally expected to mark its changes, and a later cycle changes the comparison set of concurrent work.
**Suggestion**: Confirm the submission status. If this is a discussion-period revision, highlight the changes since the submitted version. Rename the statement to match the venue template.
**Severity**: Minor
**Confidence**: 2 (I do not have the exact ICLR 2027 dates and rules)

### Detailed Comments

#### Journal Fit
The topic, the memorisation of the exact flow-matching or diffusion minimiser and the effect of guidance and composition, is squarely within ICLR's generative-modelling theory scope. Comparable exact-field papers (Bertrand et al. 2025; Kamb & Ganguli 2025; Gu et al. 2025) have appeared at ICLR/NeurIPS/ICML. The paper fits; the question is whether it is significant enough (W1).

#### Originality
What remains after the authors' own subtraction of prior work is enough for a main-conference theory paper:
- the conjunction blend with an exact threshold;
- a spectral criterion in any dimension;
- a necessary sign rule;
- extension of the reweighting results to arbitrary mixing measures and bounded-variation schedules.

The last item alone would be thin. The composition results carry the paper.

#### Significance
The conceptual message, that the regression target itself already contains off-training-set points under composition but not under guidance, is interesting. It is under-sold, and it is tied to an object that the experiments show is not reached (W1). The privacy remark is suggestive but unsupported by any setting in which a blend is actually produced.

#### Structural Coherence
Title, abstract, introduction and conclusion are consistent. The "only reweight" half and the "composition blends" half are tied together well by the (S1)/(S2) template. The headline label needs its qualifier (W2).

#### Title & Abstract
The title is accurate and neutral. The abstract is complete but overloaded with qualifiers (W4).

#### Conclusion
The conclusion addresses the research question directly and states the open problem honestly.

### Questions for Authors

1. What, in one sentence, should an ICLR practitioner who uses compositional guidance with a trained model do differently because of these results?
2. Can you estimate B, or the relevant restricted log-odds, for the conditions of any trained conditional model you have, and place common guidance strengths relative to wc?
3. Is the manuscript a discussion-period revision of an ICLR 2027 submission? If so, which sections changed?
4. Would you accept moving Figure 3 and a proof idea for Thm 5.4 into the main text at the expense of Thms 5.1–5.2 detail?

### Minor Issues

- Figure 1 panel (e) and Table 1 use "conjunction" before Section 5.5 defines it. A forward pointer in the caption would help.
- Table 2 mixes "–" (not measured) with bounds such as "≤ 3/2048". Say in the caption why the edge-midpoint rows lack the input-variant columns.
- Section 7 cites "appendix Table 13" and "appendix Figure 9", while Section 5.5 cites "Table 6 in the appendix". Use one style throughout.
