contract_role: perspective

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "Practical relevance is asserted but under-supported: diagnostics lack a recipe or cost for real models"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

**Perspective Review Report (Peer Reviewer 3)**

### Reviewer Identity
Peer Reviewer 3 (cross-disciplinary / practical). Researcher in privacy and copyright of generative models: training-data extraction, memorisation audits, data attribution, differentially private generative training. I read the mathematics as an informed outsider and do not assess the proofs; that belongs to the methodology and domain seats.

### Overall Recommendation
Minor Revision (from the cross-disciplinary seat only; D4 = warn). The framing toward copyright and privacy is unusually restrained and well caveated, so it does not mislead. What is missing is a usable bridge: the paper tells a deployer what the exact field does, but not what to measure or do on a trained model.

### Confidence Score
3

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | sprint contract reviewer/reviewer_full/v2, Phase 1 scoring plan | PARTLY_MEETS | W1, W2, W3 anchors; S1, S2 anchors | Relevance claims stay inside what is proved and are caveated, but the practical rule for copy risk is not checkable on a trained model and the near-copy (distance) notion that privacy and copyright use is not the one analysed | I do not verify the proofs; my reading of the exact-field statements is taken at face value | yes: sets D4 to warn, not block, because the framing is not misleading |

Criteria binding: unbound run; no venue-alignment claim is made.

### Summary Assessment
The paper asks which sampler modifications (label noise, label averaging, guidance and its schedules, negative prompting by substitution, compositional conjunction) can move the endpoints of the exact empirical conditional flow-matching field off the training set. The answer — mixtures and any two-field combination only reweight the training records, while a signed three-field conjunction can put positive mass on a midpoint of two records — is clean, and it gives the privacy and copyright community a useful negative message: under the memorising optimum, the common "anti-copying knobs" are not guarantees. The authors say plainly and repeatedly that every practical statement concerns the exact field, not a trained model, and their own trained networks do not reach that field at image scale. I credit this candour.

From a deployer's or auditor's position, however, the paper leaves three gaps. First, nothing in it can be run on a deployed model: the record ranking and the spectral test need the training atoms and per-condition priors, and the authors note neither ranking transfers to their trained networks. Second, the theorems concern exact support in the limit t → 1, whereas extraction and copyright concerns use near-copy criteria at a finite cutoff; trained Lipschitz networks have atomless endpoint laws, so "returns a training record with probability one" is never literally the operative risk. Third, the most interesting privacy observation — a midpoint blend reveals one record to anyone holding the other — is stated but not developed, and the off-support trained-model samples that lie near convex hulls of training pairs are explicitly not assessed for leakage. The prompt vocabulary of Table 3 may also be read by practitioners as guidance for text-to-image models, which are not tested.

### Strengths

### S1: Scope of practical claims is drawn honestly
The related-work and practice paragraphs refuse to sell the results as an attack or a defence, and the conclusion says an audit of a trained sampler has to measure blends directly. For an adjacent-field reader this prevents the most likely misreading.
**Evidence Anchor**: text: Section 2, Replication, membership and privacy "They are not an attack or a defence."

### S2: Limitations list the trained-model gap plainly
Section 8 states the learned-network scope (d ≤ 2 for most composition runs, only 10 of 27 runs finished in d = 8/32, none in d = 128, no text-conditioned samplers). This is the level of disclosure I would want before anyone cites the paper in a policy or legal context.
**Evidence Anchor**: text: Section 8, Learned networks "prompts rather than labels, are not tested."

### S3: Blends are recognised as a leak, not as novelty
The paper points out that single-record extraction criteria would call a midpoint "new", although the midpoint plus one record reconstructs the other. This is a genuine contribution to how memorisation audits should define a "copy", and it deserves more space (see W3).
**Evidence Anchor**: text: Section 1, What this means in practice "call a blend new, yet the midpoint z of ai and aj"

### S4: Endpoint noise is correctly not presented as protection
Proposition D.1 and the broader impact statement note that endpoint noise does not hide the source record and is averaged away by repeated queries, and they point to private training for formal guarantees. This matches the privacy literature's view that post-hoc output noise without calibrated sensitivity is not a defence.
**Evidence Anchor**: text: Broader impact statement "which does not by itself hide the source record"

### Weaknesses

### W1: No recipe a deployer or auditor can run on a trained model
**Problem**: The practical bullets promise that "which record is returned is computable from the labels" and that composition "marks the boundary", but the record ranking needs the training set, labels and bandwidth, and the spectral test needs the atoms tied at a candidate and each combined field's prior restricted to them. None of these is observable for a trained network's conditions, and the authors state that neither ranking transfers to their trained image networks. The paper never says what a practitioner should compute, at what cost, on a real model.
**Evidence Anchor**: text: Section 1, What this means in practice "have no closed form, and neither ranking transfers to our trained image networks."
**Why it matters**: The title question is phrased as practical guidance. Without a translation step, the results inform theory of memorisation but give auditors no procedure, and a reader may over-generalise from Table 3.
**Suggestion**: Add a short "for auditors" paragraph (main text) that turns the results into testable steps on a trained sampler, for example: (i) for a candidate pair of training records with mutual nearest-neighbour structure, run the composed sampler (conjunction of conditions that each favour one record) at increasing guidance and measure mass near the midpoint and near the convex hull; (ii) use Proposition 5.6's sign rule as a screening rule for which recipes need such testing; (iii) state that the exact-field ranking is an upper reference only when the model is known to be near the empirical optimum. If none of this is endorsed, say explicitly that the results give no deployer-side test.
**Severity**: Major
**Confidence**: 4 — core expertise: memorisation audits and extraction evaluation

### W2: Exact support in the limit is not the risk notion used for privacy and copyright
**Problem**: The central dichotomy is support at t → 1: atoms versus blends. Extraction and copyright audits use distance criteria at a finite cutoff ((ℓ2, δ)-extraction, near-duplicate retrieval). Proposition 6.1 shows that a regular trained field has an atomless endpoint law, so for real models the operative quantity is mass within δ of a record or blend, which the theorems do not bound; the Limitations concede there is no finite-cutoff bound uniform in h.
**Evidence Anchor**: text: Section 8, Theory scope "we give no bound on that mass uniform in h"
**Why it matters**: A reader from privacy or law may take "only reweights" as "still copies" and "blends" as "does not copy". Both translations depend on δ and the cutoff, which the paper does not connect to its results.
**Suggestion**: State in the practice paragraph that the results classify limiting support, not δ-near-copy probability, and either give a finite-ε corollary (e.g. mass within δ of the atoms at gap ε for the label-noise field, which seems within reach from the explicit posterior) or report the δ-near-copy fraction alongside support in the exact-field and learned experiments.
**Severity**: Major
**Confidence**: 4 — core expertise: extraction definitions; adjacent on the dynamics

### W3: The blend-as-leak observation is not followed through on trained models
**Problem**: The paper argues that a midpoint leaks a record to anyone holding the other, and Table 9 shows 0.13–0.37 of off-support CIFAR-10 samples from trained networks lie near the convex hull of their nearest training images. Yet unequal-weight combinations were not tested, and whether these samples leak a record is explicitly left unassessed.
**Evidence Anchor**: text: Section 7, label-noise reference in trained networks "so whether these samples leak a training record is not assessed"
**Why it matters**: This is the one place where the paper's theory and a trained model's behaviour may meet on a privacy-relevant question, and it is the result a privacy reader would most want. Leaving it open weakens the claimed relevance to replication.
**Suggestion**: For hull-near samples, fit the best two-image (or k-image) convex combination and report the residual and the recovery error of the second image given the first. That is cheap, uses existing samples, and would turn S3 from an aside into evidence. If not done, move the observation to future work rather than the practice bullets.
**Severity**: Major
**Confidence**: 4 — core expertise: reconstruction attacks and data attribution

### W4: Prompt vocabulary invites a text-to-image reading the theory does not cover
**Problem**: Table 3 and Figure 6 phrase recipes as "positive prompt", "negative prompt" and "conjunction", while every result assumes conditions that act as strictly positive priors over a common finite set of training atoms (e.g. Gaussian-noised labels). Text conditions in deployed samplers do not obviously have this form.
**Evidence Anchor**: table: Table 3, recipe rows phrased as positive and negative prompts
**Why it matters**: Practitioners skim tables. The sign rule may be read as advice on negative-prompt design for text-to-image systems.
**Suggestion**: Add one sentence in the Table 3 caption stating that "prompt" here means a field whose prior is positive on the training atoms, and that text-conditioned samplers are untested (Section 8).
**Severity**: Minor
**Confidence**: 4 — core expertise: copy-mitigation practice in text-to-image models

### W5: Missing connections to formal copy and memorisation definitions
**Problem**: The privacy paragraph cites differential privacy and membership inference but not the work that formalises copyright risk for generative models (near-access-freeness), the copyright-versus-privacy debate, label/counterfactual memorisation, or data attribution for diffusion models. The "which record is returned and with what probability" result under label noise is effectively an exact attribution statement and could be positioned against these.
**Evidence Anchor**: absence: Section 2 Related work, Replication, membership and privacy paragraph — expected engagement with formal copy-protection, counterfactual-memorisation and data-attribution literature; checked Section 2, Section 8, Broader impact statement and the reference list
**Why it matters**: Adjacent readers would see more clearly what the paper adds (and does not add) to provable copyright protection and auditing.
**Suggestion**: Two or three sentences positioning Theorem 4.2 as an exact attribution law of the memorising optimum, and the blend result against near-access-freeness, which measures closeness to a model that did not see a record rather than support.
**Severity**: Minor
**Confidence**: 4 — core expertise: privacy and copyright definitions for generative models

### W6: Abstract and key terms are hard for adjacent-field readers
**Problem**: The abstract uses "hyperbolic profiles", "spectral test" and "intermediate prior log-odds" without a plain-language gloss; "tie", "candidate" and "profile" are introduced only in Section 5.
**Evidence Anchor**: text: Abstract "a spectral test classiﬁes such blends in any dimension"
**Why it matters**: The paper explicitly targets practitioners and auditors, who will stop at the abstract.
**Suggestion**: One plain sentence in the abstract: a blend happens only when a sampler subtracts a condition that is "in between" the two records, as the standard conjunction of conditions does.
**Severity**: Minor
**Confidence**: 3 — adjacent field: applying general readability standards

### W7: Conference cut risks dropping the caveats that keep the framing honest
**Problem**: The paper relies on the appendix for all proofs and for most trained-model evidence; at about 9 pages the practice bullets, Table 3 and Section 8 compete with the theorems for space.
**Evidence Anchor**: text: Section 1, Organisation "All proofs are in the appendices."
**Why it matters**: If the practice caveats or the Learned-networks limitations are shortened, the remaining framing (title, practice bullets) would read as stronger than what is shown, which would move my D4 score toward block.
**Suggestion**: In a conference version keep, in the main text, the "What this means in practice" box with its first sentence, the Learned-networks limitations and Table 4; move Example 5.2, the persistence part of Theorem 5.4 and most of Section 5.4's figure to the appendix.
**Severity**: Minor
**Confidence**: 3 — adjacent field: general conference-format experience

### Detailed Comments

#### Assumption Audit
- **Explicit assumptions**: Fixed finite training set, strictly positive priors on a common support (h > 0), exact field, linear interpolant, identifying labels. All are stated. From a privacy standpoint the strict-positivity assumption is reasonable for Gaussian label noise but not for deployed text conditioning (W4).
- **Implicit assumptions**: That "on the training set" (exact equality in the limit) is the right risk notion; privacy and copyright use proximity and reconstruction (W2, W3). Also that the exact field is the relevant reference for practice; the authors' own image-scale results show trained networks are far from it, which they acknowledge.
- **Paradigmatic assumptions**: The analysis is of the memorising optimum. The generalisation literature they cite argues trained models deviate from it by design; the paper's practical value therefore depends on how close large deployed models are to the empirical optimum on duplicated or rare data, a question it does not address.

#### Cross-Disciplinary Connections
- **Parallel research**: Near-access-freeness and the copyright-versus-privacy debate; counterfactual memorisation; data attribution for diffusion models; DP diffusion training.
- **Borrowing opportunities**: Reconstruction-attack thinking (W3): treat a blend as a linear measurement of records and ask what an adversary with side information recovers.
- **Methodological borrowing**: Report δ-near-copy fractions with the retrieval protocols used in replication studies, alongside support.

#### Practical Impact
- **Real-world application**: The negative result — label noise, guidance schedules and negative prompting do not move the support under the exact field — is useful to tell practitioners that these knobs are not guarantees. The positive blend result mainly warns auditors to test conjunctions.
- **Implementation feasibility**: The spectral test and threshold wc are not computable without training atoms and per-condition priors (W1).
- **Stakeholders**: Rights holders and data subjects whose records are in pairs with mutual-nearest-neighbour structure (near-duplicates, series of similar images) are the ones exposed to blends; the paper could say so.

#### Broader Implications
- **Ethical dimensions**: The broader impact statement handles dual use reasonably (record ranking helps auditors and adversaries alike; guidance concentrating on fewer records).
- **Social impact**: Low direct impact; the risk is citation of the "only reweight" results as evidence that mitigations do or do not work in deployed systems.
- **Future directions**: Trained compositional text-to-image samplers; leakage analysis of hull-near samples; finite-cutoff, δ-based versions of the theorems.

### Cross-Disciplinary Reading Recommendations
- Vyas, Kakade and Barak (2023), "On Provable Copyright Protection for Generative Models" (ICML): near-access-freeness as a distance-to-safe-model notion to contrast with support.
- Elkin-Koren, Hacohen, Livni and Moran (2023), "Can Copyright be Reduced to Privacy?": legal-technical argument relevant to framing copy risk.
- Feldman (2020), "Does Learning Require Memorization? A Short Tale about a Long Tail" (STOC): memorisation of rare examples, relevant to which records are returned.
- Zhang et al. (2023), "Counterfactual Memorization in Neural Language Models" (NeurIPS): counterfactual definition of memorisation that could be applied to the label-noise record law.
- Zheng et al. (2024), "Intriguing Properties of Data Attribution on Diffusion Models" (ICLR) [UNVERIFIED author list]: data attribution baseline against which Theorem 4.2 is an exact attribution law.
- Ghalebikesabi et al. (2023), "Differentially Private Diffusion Models Generate Useful Synthetic Images" [UNVERIFIED venue]: DP generative training at image scale, complementing Dockhorn et al.

~~~yaml suggested-references
- title: "On Provable Copyright Protection for Generative Models"
  authors: ["Vyas, N.", "Kakade, S.", "Barak, B."]
  year: "2023"
  doi: null
  arxiv_id: "2302.10870"
- title: "Can Copyright be Reduced to Privacy?"
  authors: ["Elkin-Koren, N.", "Hacohen, U.", "Livni, R.", "Moran, S."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Does Learning Require Memorization? A Short Tale about a Long Tail"
  authors: ["Feldman, V."]
  year: "2020"
  doi: null
  arxiv_id: "1906.05271"
- title: "Counterfactual Memorization in Neural Language Models"
  authors: ["Zhang, C.", "Ippolito, D.", "Lee, K.", "Jagielski, M.", "Tramèr, F.", "Carlini, N."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Intriguing Properties of Data Attribution on Diffusion Models"
  authors: ["Zheng, X."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Differentially Private Diffusion Models Generate Useful Synthetic Images"
  authors: ["Ghalebikesabi, S."]
  year: "2023"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. What, concretely, should an auditor of a trained conditional sampler compute from your results? Is there any quantity in Theorem 4.2 or Theorem 5.5 that can be estimated without the training set?
2. Can you give a finite-ε, δ-near-copy version of "only reweight" for the label-noise field, so that the result speaks the language of extraction criteria?
3. For the hull-near off-support CIFAR-10 samples, what is the best two-image reconstruction error, and how well does it recover the second image given the first?
4. Do you expect the strictly-positive-prior model to describe text-conditioned guidance in any regime (e.g. heavily duplicated captions)?

### Minor Issues
- The practice bullet on composition mentions that practical guidance strengths exceed wc; add a sentence that this is under the exact field, as elsewhere.
- The broader impact statement could name the stakeholder group most exposed to blends: records with close near-duplicates in the training set.
