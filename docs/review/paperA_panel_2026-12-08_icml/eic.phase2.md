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

score: block
trigger: "the main text runs past the eight-page limit"

Basis: W1. The Conclusion's last ten lines fall on page 9. The other D5 findings (W3, W4, W5) are Minor and would support at most a warn on their own.

### D6: venue_fit_and_contribution

score: warn
trigger: "the significance case survives the manuscript's qualifiers but is made mainly in the appendix or closing discussion rather than in the opening framing"

Basis: W2. Scope fit, the stated advance over prior work and the accuracy of the takeaway are sound (S1, S2, S3, S10). The positive case for the named audiences sits mostly in App. A.1, App. B.3 and the Impact Statement.

## Review Body

### Reviewer Identity

Senior area chair for the ICML 2027 main track whose own research is the theory of diffusion and flow-matching models, and who regularly handles theory papers whose proofs sit mostly in long appendices (Reviewer Configuration Card #1; no criteria binding was resolved). I read the eight main-text pages as a main-track reader would, without the appendices, and used the appendices only to verify. Proof correctness, the precedence map, the learned-model experiments and the privacy semantics belong to the other seats; I do not adjudicate them here.

### Overall Recommendation

Major Revision. This is a preliminary signal; the panel decision is the synthesizer's. No new analysis is needed. The revision concerns the eight pages: their length (W1) and where the case for the paper's audience is made (W2).

### Confidence Score

4. High confidence on venue fit, presentation, framing and submission readiness. I did not verify proofs or adjudicate precedence.

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D5: page limit and template | Contract D5; Phase 1 block trigger (i); 8-page format given in the seat brief | DOES_NOT_MEET | W1, text: p. 9, review lines 440–449 | The Conclusion runs ten lines onto page 9 | None identified; read from the page breaks of the review copy | Yes: grounds for desk rejection if uncorrected; cutting about ten lines repairs it |
| D5: the main text carries the results without the appendix | Contract D5; card focus 2 | PARTLY_MEETS | S2, S5; W3 (abstract); W4 (p. 5, review line 238) | Results are stated with settings and proof pointers, but the abstract and some main-text pointers rely on items that exist only in the appendix | Judged as a main-track reader; proofs not checked | Not by itself |
| D5: figures and tables tied to claims | Contract D5 | MEETS | S4 (Table 1); Figures 1 and 2; Tables 2 and 3 | Each is cited where the text relies on it, with sources, seeds and spreads stated | Figures seen only through text extraction | No |
| D5: required statements | Contract D5; format given in the seat brief | MEETS | S8 (p. 9, review lines 451–494) | AI Use and Impact Statements are present and specific | None identified | No |
| D5: reproducibility statement and artifact description | Contract D5; card focus 3 | PARTLY_MEETS | S6 (review line 745); W5 (absence) | Scripts are mapped to every figure and table; hardware, compute budget and software versions are missing | Supplementary archive not inspected | Not by itself |
| D5: anonymisation | Contract D5; card focus 3 | MEETS | S9 (p. 1, review lines 048–050) | No names, affiliations, links or acknowledgements anywhere in the 86 pages | Supplementary archive not inspected | No |
| D6: scope fit | Contract D6 | MEETS | Summary; Journal Fit | ODE theory of the regression target of generative models, and memorisation | None identified | No |
| D6: advance over closest prior work, as stated in the main text | Contract D6; card focus 3 | MEETS | S3 (p. 2, review lines 085–087); S10 (p. 6, review lines 291–292) | The new and the inherited parts are separated precisely | Precedence verdict deferred to the domain seat | Yes, if that seat finds the core already established |
| D6: significance once the paper's own qualifiers are applied | Contract D6; Phase 1 warn trigger (i); card focus 1 | PARTLY_MEETS | W2 (p. 2, review lines 086–089) | The case survives for memorisation theorists, but its practical substance is outside the eight pages | Area-chair judgement | Yes: basis of the D6 warn |
| D6: title, abstract and contributions match what is proved | Contract D6; card focus 2 | MEETS | S1 (abstract, review lines 040–044); S2 | The exact-field scope is stated in the title, abstract, introduction and conclusion; the takeaway is not inflated | Proof correctness not assessed | No |
| D1 to D4 | Contract eligible_roles | NOT_ASSESSED | — | Outside this seat's eligible roles | — | No |

### Summary Assessment

The paper studies the exact conditional flow-matching field of a finite training set, which is the regression target a network is fitted to. It asks which sampling interventions move the field's endpoints off the training set.

For priors strictly positive on a common support (Gaussian label noise on labels that identify each example), the paper shows:
- Positive mixtures, bounded-variation guidance schedules and every fixed affine combination of two fields only reweight the atoms (Theorems 5.1 and 5.2). These extend fixed-strength results that the paper credits to prior work.
- Leaving the training set needs a signed combination of three or more fields.
- The two-atom conjunction blends exactly above w_c = 1/sinh² B, in every training set (Theorem 5.3, Corollary C.13).
- In any dimension, a spectral test decides attraction at hyperbolic profiles (Theorem 5.4).
- A sign rule requires the subtracted field to have intermediate log-odds (Proposition 5.5).

The work fits a machine-learning main track, and the contributions list maps onto numbered results. The title, abstract and conclusion state the exact-field scope plainly, so a reader leaves with a correct takeaway.

Two problems stand between the manuscript and submission:
1. The main body runs ten lines onto page 9. On its own, this would draw desk rejection.
2. The case that main-track readers should care survives the paper's own qualifiers but is made mostly outside the eight pages. By the paper's own statement, its regime is not classifier-free guidance as trained in practice, and trained networks miss the blends. The one result for shared labels (Theorem B.7), the practice list and the data-holder consequences sit in the appendix and the Impact Statement.

### Strengths

### S1: A correct takeaway within the eight pages

The title, abstract, introduction and conclusion all say that the results concern the exact field and not trained samplers. The abstract closes on what is not shown, so no reader leaves with an inflated claim. This is the main reason D6 is warn rather than block.

- **Evidence Anchor**: text: Abstract, review lines 040–044: "None of this is shown for trained samplers"

### S2: Contributions mapped to numbered results

Each of the four contributions names the results that prove it:
- Proposition 5.5 and Table 7.
- Theorem 5.3, Corollary C.13 and Theorem 5.4.
- Theorems 5.1–5.2 and Lemma C.4.
- Proposition D.1 and Section 7.

Each main-text theorem ends with a pointer to its proof.

- **Evidence Anchor**: text: p. 2, Contributions, review line 101: "A sign rule for leaving the training set"

### S3: Precedence conceded precisely

Contribution 3 separates what is inherited from what is new:
- Inherited: the part of Theorems 5.1–5.2 that follows from Jiang & Ma (2026) with Liu & Zuazua (2026).
- New: arbitrary mixing measures, and schedules of bounded variation (Lemma C.4).

Section 2 places the symmetry-breaking literature and the composition literature. A reader can tell what is claimed as new.

- **Evidence Anchor**: text: p. 2, Contributions item 3, review lines 085–087: "At fixed strength this follows from Jiang & Ma (2026) with Liu & Zuazua"

### S4: A one-glance map of the answer

Table 1 lists every intervention with its endpoint support and the result that proves it, and states what is not covered. Figure 1 shows the same answer on three atoms and on a CIFAR-10 pair.

- **Evidence Anchor**: table: Table 1, p. 3, review lines 110–131

### S5: A proof roadmap for an 86-page submission

Table 5 tells a reviewer which appendix proves which result, and with which ingredients. This makes the appendices checkable without reading them from front to back.

- **Evidence Anchor**: table: Table 5 (proof roadmap), App. A, p. 14, review lines 715–741

### S6: Scripts mapped to every figure and table

The reproducibility statement names the scripts behind each figure and table. The Artifacts paragraph of App. F.2 gives the results folder for each. Where an original script was not kept, the paper names its replacement and states how far it agrees with the archived outputs.

- **Evidence Anchor**: text: App. A, Reproducibility statement, review line 745: "All numbers are produced by code in the supplementary material (anonymised for review)"

### S7: Numerical evidence labelled by what it can show

Section 7 does four things:
- It separates checks that could fail from a sanity check that cannot.
- It says which numbers are certified by interval arithmetic.
- It says which are uncertified magnitudes.
- It keeps learned-network results apart from exact-field results.

- **Evidence Anchor**: text: p. 8, Section 7, review lines 412–414: "Exact-field computations are finite-time evaluations, not proofs"

### S8: Required statements present and specific

The AI Use Statement says what the tools were used for, and states that the theorems and proofs are the authors' own and were verified by the authors. The Impact Statement states two things, each with the scope under which it holds:
- the negative consequence for sensitive data;
- the dual use of the composition thresholds.

- **Evidence Anchor**: text: p. 9, AI Use Statement, review lines 453–454: "We used large language models as programming assistants"

### S9: Clean anonymisation

The author block and the affiliation footnote use the template placeholders. I found no names, affiliations, repository links, acknowledgements or self-identifying citations in the main text or the appendices. The supplementary material is described as anonymised.

- **Evidence Anchor**: text: p. 1, affiliation footnote, review lines 048–050: "Anonymous Institution, Anonymous City"

### S10: A clean, quotable mechanism

The new mechanism is easy to state:
- For a single field, the tie of two training examples is unstable, the symmetry breaking described in prior work.
- No fixed combination of two fields with positive priors changes this.
- A fixed signed combination of three fields, the conjunction, reverses it above an explicit threshold.

On the manuscript's own positioning, this is a result that main-track theorists can quote and build on. The precedence verdict belongs to the domain seat.

- **Evidence Anchor**: text: p. 6, Section 5.3, review lines 291–292: "new is that a signed combination of three fields reverses it"

### Weaknesses

Each weakness below gives its band, a typed anchor and my confidence. Bands are set by decision impact alone.

### W1: The main body runs onto a ninth page

- **Severity**: Critical
- **Evidence Anchor**: text: p. 9, Conclusion, review lines 440–449: "fields with a subtracted one, intermediate at a two-atom tie."
- **Confidence**: 5 — read directly from the page breaks and page numbers of the review copy

The format given for this review is an 8-page main text; references, the Impact Statement, the AI-use statement and the appendices do not count. Page 8 ends at review line 439, in the middle of the Conclusion. The Conclusion's last ten lines (440–449) open page 9, before the AI Use Statement.

An over-length main body is a standard ground for desk rejection at venues with a fixed page limit. Uncorrected, this defect alone would end the submission whatever its merit, so I rate it Critical on decision impact, not on effort: a cut of about ten lines removes it. Two places to cut:
- The Conclusion restates the abstract almost point by point.
- The statement that the results concern the exact field rather than trained samplers recurs about six times in the eight pages (see W2).

### W2: The case for main-track readers is made mostly outside the eight pages

- **Severity**: Major
- **Evidence Anchor**: text: p. 2, Section 1, review lines 086–089: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels"
- **Confidence**: 4 — an area-chair judgement of significance; precedence and the learned-model evidence are left to the other seats

The paper's own qualifiers are stated with care:
- The headline regime, label noise on labels that identify each example, is by the paper's statement not the regime of classifier-free guidance as trained in practice.
- The threshold uses a label-kernel B that, in the paper's words at review lines 146–148, has no direct analogue for class or text conditioning.
- Standard velocity networks miss the blends (Table 2).
- No result orders a trained sampler's leakage below the exact field's.

The takeaway is therefore correct. What is thin is the positive case. Within the eight pages, the significance for the named audiences (theorists of memorisation, and a data holder who wants a memorising-limit reference) rests on one sentence that names them and one paragraph, "What transfers to trained samplers". That paragraph gives a single transferable inference and then lists what does not transfer.

The material that would carry the case sits elsewhere:
- **Theorem B.7.** This is the only result in the hard-conditioning, shared-label regime the paper associates with classifier-free guidance. It gives a two-class tie positive probability for every w ≥ 0, and "virtual atoms" off the training set. It is appendix-only and local; the main text reaches it through one clause in Section 1 and the caption of Table 1.
- **The practice list.** The "What this means in practice" list is in App. A.1, which says it expands the Section 1 paragraph.
- **The data-holder consequences.** Which record is returned depends on the query, the bandwidth and the labels; endpoint noise is averaged away by repeated queries; formal guarantees need private training. These sit in the Impact Statement.

A reader who stops at page 8 learns precisely what the paper does not claim, but not why the exact-field answer should change what a memorisation theorist, a guidance or composition researcher, or a data holder does next.

This stays a warn and not a block under my Phase 1 plan. The case does survive the qualifiers for memorisation theorists, the main text carries the theorems, and the one transferable inference is in Section 1.

Suggested repair, with no new analysis:
1. State Theorem B.7(c) in Section 5.5 in three to five lines, as the class-label counterpart of Theorem 5.3, with its locality caveat.
2. Replace two of the repeated exact-field disclaimers with the two strongest App. A.1 bullets.
3. Turn the passing mention of noise-augmented conditioning and of top-half inpainting into the opening motivation for the regime.

### W3: The abstract cannot be parsed without the paper

- **Severity**: Minor
- **Evidence Anchor**: text: Abstract, review lines 033–036: "the signs of the eigenvalues of a signed posterior covariance decide whether a hyperbolic profile attracts an open set of sources"
- **Confidence**: 4 — read as a main-track reader without the body of the paper

The abstract is accurate but uses B, w_c, "tie", "blend", "hyperbolic profile" and "signed posterior covariance" without saying what they are. A reader cannot tell what "exactly above w_c = 1/sinh² B" measures without knowing that B is the restricted log-odds of the combined conditions at the tie. On OpenReview-style listings, the abstract is often the only text a reader sees.

Suggested repair:
- Gloss B in words, for example as how strongly each condition favours its own example.
- Define a blend as an off-training-set endpoint with positive probability.
- Compress the spectral sentence to its consequence, a test that decides attraction in any dimension.
- The words freed can go to the regime's practical motivation (W2).

### W4: Main-text pointers lead to items that exist only in the appendix

- **Severity**: Minor
- **Evidence Anchor**: text: p. 5, Section 5.1, review line 238: "Strict positivity of the priors is essential. By Fact 4.1(b)(i)"
- **Confidence**: 4 — each pointer checked against the main-text numbering of results and equations

Several items the eight pages cite as if they were on the page exist only in the appendix:
- **Fact 4.1 and Theorem 4.2** carry main-text numbers but are stated only in App. A.3. Section 4 says so, but Section 5.1 then cites "Fact 4.1(b)(i)".
- **Equation (21)** is cited in the proof idea of Theorem 5.3 and in the caption of Figure 2, where its zeros are plotted. Main-text equations stop at (13).
- **The velocity v_p in (3)** is introduced through Lemma B.3.
- **The paper's terms** are related to standard usage only in appendix Table 4.

Each item can be recovered with effort. Together, they mean the eight pages do not quite stand alone, which matters at a venue whose reviewers need not read appendices.

Suggested repair:
- Flag appendix-only items at the point of citation.
- Give F_w in one display in Section 5.3.
- Consider giving the results stated only in App. A.3 appendix numbers.

### W5: The reproducibility statement omits compute and software versions

- **Severity**: Minor
- **Evidence Anchor**: absence: Reproducibility statement (App. A, p. 14) and Artifacts paragraph (App. F.2, p. 86) — expected hardware, compute budget and software versions for the exact-field integrations and the trained networks; checked main text, Reproducibility statement, App. F.1, App. F.2 with its Artifacts paragraph, and a search of all 86 pages for GPU, CPU, hours, CUDA and Python
- **Confidence**: 4 — App. A and App. F read in full, plus a text search

The statement maps scripts to every figure and table (S6). What it lacks:
- **Hardware and compute.** No hardware type, run time or compute budget is given.
- **Software versions.** NumPy, mpmath and PyTorch are named only in passing, without versions. A GPU appears only in an out-of-memory note.
- **Seeds in one place.** Seeds are given where each experiment is described (geometry seeds 201–205, seed 20261121, problem seeds 1001–1005, among others) but are not collected.

A reader can locate the code and data, but not the compute needed to rerun the learned-network and CIFAR-10 parts.

Suggested repair: add a short compute paragraph and a seed table to the reproducibility statement. The compute paragraph should give the hardware, the time per experiment family, and the library versions or a lock file in the archive.

### Detailed Comments

#### Journal Fit

- **Scope.** The subject is squarely within a machine-learning main track: the ODE dynamics of the regression target of flow-matching models under guidance and composition, read as a statement about memorisation. The cited community is the right one: exact-field memorisation, symmetry breaking at ties, composition operators and guidance theory.
- **Format.** The single format defect is the page overflow (W1). Both required statements are present (S8), anonymisation is clean (S9), and Appendix A openly holds material that the conference version moves out of the main text.
- **Appendices.** The appendices run to page 86. Reviewers may not read them, which is why W2 and W4 matter more here than they would at a journal.

#### Originality

- **The advance as stated.** The manuscript states its advance precisely. Theorems 5.1–5.2 extend fixed-strength results the paper attributes to Jiang & Ma (2026) and Liu & Zuazua (2026); the paper itself presents them as extensions. The weight of the advance rests on three results:
  - the exact two-atom conjunction threshold in every training set (Theorem 5.3 with Corollary C.13);
  - the spectral criterion (Theorem 5.4);
  - the sign rule (Proposition 5.5).
- **My view of its size.** Taking the paper's positioning at face value, this is a genuine main-track-sized theoretical contribution. The mechanism in S10 is new as framed, and the threshold is exact rather than a bound.
- **Precedence.** I make no precedence verdict; that belongs to the domain seat. If that seat finds the conjunction threshold or the sign rule already established, my D6 judgement would need revisiting.

#### Significance

- **For memorisation theorists** the significance holds. The exact field is their standard object, and the paper gives a sharp dichotomy between interventions that reweight and those that blend, with an exact threshold and a criterion that generalises to any dimension.
- **For guidance and composition researchers** the paper's own qualifiers limit what the main text offers:
  - the regime uses identifying labels;
  - classifier-free guidance with condition dropout on shared labels is covered only by the local, appendix-only Theorem B.7;
  - trained networks miss the blends;
  - whether trained compositional samplers come near the blends is left open.
- **For the data holder** the one actionable inference is in Section 1: a reweighting intervention leaves the target on the training set, so any reduction of copying comes from the fit and may shrink as the fit improves. What to do instead appears only in App. A.1 and the Impact Statement.
- **Verdict.** This is the basis of the D6 warn (W2). The significance case survives, but the opening framing spends its space on what does not transfer.

#### Structural Coherence

- **Consistency.** Title, abstract, introduction, Table 1 and conclusion agree. The conclusion answers the title's question for the exact field and names what stays open. I found no over-promising.
- **Ordering.** Sections 6 and 7 keep learned-network evidence apart from exact-field evidence, which keeps the takeaway honest.
- **Space.** The statement that the results concern the exact field and not trained samplers appears in the abstract, twice in Section 1, in Sections 6 and 9, and again in the Impact Statement. Saying it once forcefully in Section 1 and once in the limitations would pay for both W1 and W2.
- **For the other seats.** Two analysis scripts were not kept and were replaced by rebuilt ones (App. F.1 and F.2), and the d = 8 and d = 32 grid is incomplete (10 of 27 planned runs). The paper discloses both and labels the grid an anecdote. I leave their weight to the methodology seat.

#### Title & Abstract

- **Title.** It is accurate: it names the exact conditional flow and asks the question the paper answers.
- **Abstract.** It is accurate and well qualified, but too dense for a first read (W3).

#### Conclusion

- **Content.** The Conclusion summarises the results accurately and ends on the open question about trained compositional samplers.
- **Length.** It is the paragraph that overflows the page limit (W1). Shortened to the dichotomy, the threshold and the open question, it would fit on page 8.

### Questions for Authors

1. Can Theorem B.7(c) be stated in the main text in a few lines as the class-label counterpart of Theorem 5.3? What prevents a global statement in that regime?
2. In which deployed conditioning setups do labels identify training records (for example noise-augmented conditioning signals, or inpainting from the top half of an image as in your CIFAR-10 example)? Naming them in Section 1 would make the regime's relevance concrete.
3. What should a data holder do differently after reading the paper? Could the App. A.1 list be condensed into two sentences in Section 1 or Section 9?
4. The threshold uses the label-kernel B, which has no analogue for class or text conditioning. Is there a computable proxy, such as the restricted log-odds of the combined conditions at a tie, that would let a practitioner estimate w_c for a trained model?
5. Will the supplementary archive record the hardware, the run times and the software versions (or a lock file) for the learned-network and CIFAR-10 experiments?

### Minor Issues

- **Notation.** The symbol D denotes the training set (Section 3), the matrix C_u − C_av in Theorem 5.4(d), and the derivative operator D_L in (9). Rename the matrix.
- **Artifact names.** Script and folder names carry an internal "paperA" prefix and dates, and one script is a server shell script. The folder named for "table9" holds Table 10 (App. F.2, Artifacts paragraph, and App. F.1). None of this identifies the authors. Renaming by table and figure number before release would make the archive easier to navigate.
- **Figure text.** In text extraction, the plotted labels of Figures 1 and 2 come out with substituted glyphs (a minus sign as an inverted exclamation mark, a star as a question mark). If these are Type 3 fonts from the plotting library, re-export the figures with embedded standard fonts and check the venue's font requirements; screen readers and search depend on it.
- **Space.** The Figure 1 caption and Table 1 caption repeat scope qualifiers that Section 1 also states; trimming them is another source of the lines W1 needs.
