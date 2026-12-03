contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "Positioning gaps such as missing relevant related work, imprecise or overstated deltas against concurrent work"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Domain Review Report (Peer Reviewer 2)

Reviewer identity: senior researcher in the theory of diffusion and flow-matching models, working on memorisation versus generalisation of the empirical minimiser and on the theory of classifier-free guidance and compositional generation (configuration card accepted by the author).

Overall recommendation (domain view only, not an editorial decision): Major Revision.

Confidence: 4. Confidence describes uncertainty and scope only.

Calibration status: `NOT_CALIBRATED`

Criterion-bound judgements (no venue criteria were bound; the only criterion is contract dimension D2):

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | sprint contract D2 | PARTLY_MEETS | W1, W2, W3, W4; S1, S2, S3, S4 | Prior work is represented carefully and the deltas against the closest concurrent work hold as far as I can check; the gaps are positioning and model fidelity, not factual errors | I did not verify the measure-theoretic and invariant-manifold proofs; the theorem-level content of 2026 arXiv preprints was checked only at abstract level | yes: drives the warn on D2 |

#### Summary assessment

The paper studies where the exact (empirical) conditional flow-matching field sends its samples under the interventions practitioners apply: label noise, positive mixtures, guidance (fixed or scheduled), two-field affine combinations, and the score-sum conjunction of compositional generation. The domain-level message is a dichotomy. With strictly positive priors on a common finite support, anything built from one or two exact fields ends on a training atom almost surely. A signed combination of three fields, of which the equal-weight conjunction of Liu et al. (2022) is the canonical example, can turn the tie between two atoms from repelling into attracting and so put positive mass on a blend. A sign rule (Prop. 5.5) says that at a two-atom tie this requires subtracting a field whose restricted log-odds lie strictly between those of the others.

As a contribution to the theory of memorisation this is, to my knowledge, new. The closest prior result, the midpoint trajectory of Liu & Zuazua (2026, Remark 2.7), is a null-set exceptional trajectory for two fields. The symmetry-breaking literature (Raya & Ambrogioni 2023; Biroli et al. 2024) concerns the instability of the tie for a single field. Neither shows that a fixed signed combination re-stabilises the tie on a set of positive measure. The "new here" deltas against Jiang & Ma (2026), Liu & Zuazua (2026), Azangulov et al. (2026) and Cao et al. (2026) are stated modestly and, as far as I can verify, accurately. My concerns are domain fidelity and positioning. The dichotomy lives entirely in the positive-prior, common-support regime, while the regime in which classifier-free guidance and prompt composition are actually trained (hard conditioning with dropout, conditions with different supports) is not covered, and there even a plain average blends (W1). The connection to the symmetry-breaking and associative-memory view of the exact field, and a few lines of composition and guidance theory, are missing or relegated to the appendix (W2 to W4).

#### Strengths

### S1: Honest, specific deltas against the closest concurrent work
The main text states which parts of Theorems 5.1 and 5.2 already follow from Jiang & Ma (2026) with Liu & Zuazua (2026) at fixed strength. It names exactly what is new (arbitrary mixing measures, bounded-variation schedules, three-field conjunctions), and Appendix C.1 with Table 8 spells out each prior result's dynamics, assumptions and conclusion. I confirmed that Jiang & Ma (arXiv:2607.19725, v2 6 Aug 2026), Liu & Zuazua (arXiv:2605.12231, v2 29 Oct 2026, retitled as stated), Cao et al. (arXiv:2605.07220, v2 22 May 2026) and Cai et al. (arXiv:2609.06947, v1 7 Sep 2026) exist with the titles, authors and version dates given, and that their abstracts match the scope the manuscript attributes to them.
Evidence Anchor: text: §1 Contributions item 3, lines 95–96 "At fixed strength this follows from Jiang & Ma (2026) with Liu & Zuazua (2026)"

### S2: Score-sum conjunction versus product of experts is drawn correctly
The paper separates the score-sum conjunction from the product-of-experts target, following Du et al. (2023), and observes that on strictly positive priors over the atoms the product is again a positive prior and so ends on an atom (Thm. 5.1). I checked that this also holds for the guided product target, proportional to p_unc^(1−Σw_k) Π p_k^(w_k), whose restriction to the atoms is a positive weight vector. The blends are therefore correctly attributed to the score-sum, not to the intended compositional law.
Evidence Anchor: text: §2 Guidance and composition, lines 133–134 "our blends belong to the score-sum conjunction, not to the product"

### S3: The velocity-form conjunction is the one practitioners use
Eq. (17) reproduces the conjunction of Liu et al. (2022) with equal weights. Because the coefficients sum to one and, under the linear interpolant, the velocity is an affine function of the score with condition-independent coefficients, the velocity form and the score/noise form coincide. Unequal per-condition weights are reached through w = K·s − 1 with the subtracted unconditional field, so the equal-weight restriction loses little. Theorem 5.4 also allows general constant coefficients.
Evidence Anchor: equation: Eq. (17), the identity with coefficient −w on the unconditional field

### S4: The threshold and its asymptotics are correct
In the two-atom configuration B = u0ℓ/h² is exactly half the prior log-odds at label ±u0, the averaged posterior mean has slope sech²B at the tie, and (1+w)sech²B − w < 0 is equivalent to w > 1/sinh²B ≈ 4e^(−2B). The interpretation (more confident conditions blend at smaller guidance) follows correctly.
Evidence Anchor: equation: Eq. (13), wc = 1/sinh²B and its use at lines 388–389

### S5: The exact-field scope is stated plainly
The abstract, introduction and Section 6 keep the exact field apart from trained networks, and Prop. D.1 (Lipschitz networks have atomless endpoint laws) makes the gap explicit rather than implying that deployed samplers blend.
Evidence Anchor: text: Abstract, lines 20–22 "All statements concern the exact field"

#### Weaknesses

### W1: The dichotomy rests on the positive common-support regime, which is not the regime in which guidance and composition are trained
The headline claims (mixtures and two-field combinations only reweight; three signed fields can blend) hold only when every combined field has a strictly positive prior on the same finite support, modelled by Gaussian label noise h > 0. The paper itself shows that under hard conditioning (h = 0), the training regime of classifier-free guidance with condition dropout, a plain fixed average of two conditional fields already sends every source to a weighted average of atoms (Eq. 11). The conjunction at h = 0, and composition of conditions with different supports (the typical case of composing distinct prompts), are explicitly not covered. The support for h > 0 as the relevant regime is thin. Ho et al. (2022) add noise to a low-resolution image used as conditioning, not to class labels or text embeddings. CADS (Sadat et al. 2024) noises the conditioning only at inference. The paper gives no argument that a deployed text-conditioned sampler's exact field has strictly positive priors over a common support. A domain reader can therefore not tell whether the reweight-versus-blend boundary is a property of composition or of the label-noise model. The main text should argue why the positive common-support regime approximates practice (for example, smooth text encoders that give every image positive weight under every prompt). It should state prominently that at h = 0 the boundary moves, since even two-field averages blend there. Ideally it should give at least the h = 0 conjunction case, which the paper's own tools appear to handle in one dimension. The title and the Contribution 1 heading ("Composition is where the exact field leaves its training set") should carry the regime qualifier.
- **Severity**: Major
- **Evidence Anchor**: text: §8 Limitations, line 466 "The results need strictly positive priors on a common support"
- **Confidence**: 4 — direct knowledge of CFG training practice and of the cited conditioning-augmentation papers

### W2: The blend mechanism is not connected to the symmetry-breaking and associative-memory view of the exact field
In the τ-time reduction the composite flow is ẋ = F(ζ) − x with F a signed sum of tanh terms (Eqs. 14, 19, 21). This is the same self-consistency structure as the Curie–Weiss and associative-memory descriptions of the exact score. In that literature the tie between two training points is the unstable symmetric fixed point whose destabilisation is speciation or symmetry breaking (Raya & Ambrogioni 2023; Biroli et al. 2024), and stable symmetric combinations of stored patterns are the classical "mixture" or "spurious" states of Hopfield-type memories (cf. Pham et al. 2025, cited; Ambrogioni 2024 on diffusion models as associative memories). Theorem 5.3 can be read as guidance-induced re-stabilisation of the symmetric fixed point, a reversal of the speciation bifurcation. Stating this would make the novelty claim sharper: the new part is that a fixed signed three-field combination stabilises the tie on a positive-measure basin. It would also pre-empt the objection that the result restates known tie behaviour. At present Raya & Ambrogioni and Biroli et al. appear only in Appendix A.2, as background on memorisation, and the main text never relates the blend to them.
- **Severity**: Minor
- **Evidence Anchor**: text: Appendix A.2, line 1332 "describe the choice as a symmetry breaking"
- **Confidence**: 4 — works on this line of exact-score analysis

### W3: Missing related work on guidance theory and on composition operators
Three lines of relevant literature are absent. (i) High-dimensional theory of classifier-free guidance in the Biroli–Mézard tradition (Pavasovic et al., arXiv:2502.07849, 2025), which analyses how guidance distorts the sampled law, including the speciation and collapse regimes that this paper's exact-field setting sits in. (ii) The origin of the summed-energy conjunction and negation operators in compositional EBMs (Du, Li & Mordatch, NeurIPS 2020) and the product-of-experts formulation itself (Hinton 2002), which the paper attributes only to Du et al. (2023). (iii) Binary composition operators for diffusion models that explicitly subtract one model from another, such as the contrast operator of Garipov et al. (NeurIPS 2023), which bear directly on the sign rule of Prop. 5.5 and Table 6. None changes a result; all sharpen the claim that "we are not aware of an analysis of that question."
- **Severity**: Minor
- **Evidence Anchor**: absence: §2 and Appendix A.2 related work — expected high-dimensional CFG theory and the energy-based origin of composition and contrast operators; checked §1, §2, Appendix A.2, Appendix C.1, reference list
- **Confidence**: 4 — Pavasovic et al. confirmed on arXiv this session; the others from my own knowledge of the composition literature

### W4: The closest concurrent analysis of the exact flow-matching field under CFG is cited only in an appendix
Cai et al. (2026) study trajectories of the exact flow-matching field under fixed-strength classifier-free guidance, the same object as Section 5.2. The main-text paragraph that states the deltas against concurrent work (lines 123–128) names Liu & Zuazua, Jiang & Ma, Azangulov et al. and Cao et al., but not Cai et al., who appear only at the end of Appendix C.1. Since ICLR reviewers need not read appendices, the one-sentence delta (Cai et al. locate trajectories in sets and do not identify limits) belongs in Section 2.
- **Severity**: Minor
- **Evidence Anchor**: text: Appendix C.1, line 1661 "For the flow-matching field itself, Cai et al. (2026) follow single trajectories"
- **Confidence**: 5 — checked both the main text and the appendix; Cai et al. confirmed on arXiv

### W5: "Guided label averaging" is an artefact framing for the conjunction
Theorem 5.3 is introduced as guidance applied to an average over two shifted labels ±u0 around a query. No sampler does this. The object's relevance comes only from Section 5.5, which re-identifies it as the conjunction with "the average over nearby labels replaced by the average over the conditions being combined." Leading with the conjunction (two conditions favouring a1 and a2, guided against the unconditional field), with label averaging as a remark, would make the result read as the natural object it is and pre-empt the suspicion that the setting was chosen to make three fields appear.
- **Severity**: Minor
- **Evidence Anchor**: text: §5.3, line 304 "Theorem 5.3 (Three fields can blend: guided label averaging)"
- **Confidence**: 4 — the identification in §5.5 is exact, so this is presentation of a domain object, not an error

### W6: The almost-sure memorisation statement is attributed partly to works that do not prove it
The introduction attributes "its flow returns training examples almost surely" to Gu et al. (2025), Biroli & Mézard (2023), Gao & Li (2024) and Bertrand et al. (2025). Biroli & Mézard analyse collapse regimes in the large-dimension limit, and Gu et al. is largely empirical. The pathwise almost-sure statement for finite data is Wan et al. (2025, Thm. 5.3), which the paper cites correctly elsewhere (Table 8). The citation should be split: memorisation of the empirical minimiser (as cited) versus the almost-sure endpoint statement (Wan et al.).
- **Severity**: Minor
- **Evidence Anchor**: text: §1, line 30 "almost surely (Gu et al., 2025; Biroli & Mézard, 2023; Gao & Li, 2024; Bertrand et al., 2025)"
- **Confidence**: 3 — based on my reading of these papers' main results; I did not re-open them this session

### W7: Terminology departs from field conventions without a mapping
"Intervention" carries a causal-inference meaning in ML and here just means a modification of the sampling field. "Blend" names what the hallucination literature calls mode interpolation (Aithal et al. 2024, cited) and what the associative-memory literature calls a mixture or spurious state. "Profile" (a root of the blow-up equation M(ξ) = z) is non-standard. A short sentence mapping these terms to their usual names would help domain readers.
- **Severity**: Minor
- **Evidence Anchor**: text: Table 1 header, line 76 "Intervention on the exact field"
- **Confidence**: 4 — field-convention judgement

#### Detailed comments

Literature review. Coverage of the memorisation-of-the-empirical-minimiser line, closed-form smoothing and locality, and the 2025–2026 convergence results is strong and up to date. The synthesis is critical rather than enumerative (Table 8 is a model of how to position against concurrent theory). Gaps: high-dimensional CFG theory, the EBM origin of composition operators, the symmetry-breaking and associative-memory link (W2, W3), and Cai et al. in the main text (W4).

Theoretical framework. Working with the exact field is the right object for a "what is the model asked to produce" question, and the paper says clearly that it is not a statement about trained networks. The fixed-point and volume-expansion template (S1/S2 steps) is standard dynamical-systems reasoning applied correctly at the level I checked. The main fidelity question is the choice of regime (W1).

Academic argument quality. I found no factual error in the domain-level claims I checked: Eq. (17), the PoE argument, the threshold, the Ho et al. and CADS characterisations, and the descriptions of Chidambaram et al., Wu et al., Bradley et al. and Skreta et al. The Skreta et al. remark (state-dependent AND weights steer towards equal-density points, so may reach ties more easily) is an insightful and correctly hedged observation. One attribution is imprecise (W6).

Contribution to the field. The contribution is theoretical and conceptual. It locates the boundary between interventions that only reweight the empirical atoms and those that can create off-support mass, it identifies the score-sum conjunction (not the product) as the one that crosses it, and it gives a checkable sign rule. Relative to Liu & Zuazua (2026), who leave open which equilibria are reached for two fields, the three-field positive-measure basin is a real step. The sign rule is elementary once (19) is written, but useful. On overclaiming, the abstract and limitations are careful; the regime qualifier should also reach the contribution headings (W1).

#### Missing key references
- Pavasovic, Verbeek, Biroli & Mézard (2025), arXiv:2502.07849: high-dimensional CFG theory in the same exact-score tradition (confirmed on arXiv this session; the current title differs from v1).
- Du, Li & Mordatch (2020), Compositional Visual Generation with Energy Based Models, NeurIPS: origin of the summed-energy conjunction and negation.
- Hinton (2002), Training Products of Experts by Minimizing Contrastive Divergence, Neural Computation: the product-of-experts formulation.
- Garipov et al. (2023), Compositional Sculpting of Iterative Generative Processes, NeurIPS: subtractive and contrast composition operators.
- Ambrogioni (2024), In Search of Dispersed Memories: Generative Diffusion Models Are Associative Memory Networks, Entropy: associative-memory reading of the exact score, relevant to blends as mixture states.

~~~yaml suggested-references
- title: "Classifier-Free Guidance: From High-Dimensional Analysis to Generalized Guidance Forms"
  authors: ["Lehman Pavasovic, K.", "Verbeek, J.", "Biroli, G.", "Mézard, M."]
  year: "2025"
  doi: null
  arxiv_id: "2502.07849"
- title: "Compositional Visual Generation with Energy Based Models"
  authors: ["Du, Y.", "Li, S.", "Mordatch, I."]
  year: "2020"
  doi: null
  arxiv_id: null
- title: "Training Products of Experts by Minimizing Contrastive Divergence"
  authors: ["Hinton, G. E."]
  year: "2002"
  doi: null
  arxiv_id: null
- title: "Compositional Sculpting of Iterative Generative Processes"
  authors: ["Garipov, T.", "De Peuter, S.", "Yang, G.", "Garg, V.", "Kaski, S.", "Jaakkola, T."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "In Search of Dispersed Memories: Generative Diffusion Models Are Associative Memory Networks"
  authors: ["Ambrogioni, L."]
  year: "2024"
  doi: null
  arxiv_id: null
~~~

#### Questions for authors
1. In a text-conditioned sampler, what in the exact field plays the role of h > 0? Is there a reason to expect strictly positive priors on a common support for the prompts that are actually composed?
2. Can the h = 0 conjunction (two hard-conditioned fields guided against the unconditional field) be classified with the one-dimensional reduction of Section 5.3? It looks tractable and would close the most practically relevant gap.
3. The Cao et al. (2026) abstract emphasises DDIM/DDPM discretisations. Please confirm that their Theorem 3.1 is the continuous deterministic statement you describe.
4. Does the sign rule extend to K-atom ties at circumcentres (beyond Table 6's regular-simplex row), or is "intermediate" ill-defined there?

#### Minor issues
- Contribution 4 and Section 6 call Pham et al. (2025) attractors "spurious attractors". Make clear whether these coincide with the blends here.
- Kim et al. (2026, NeurIPS) and Sesmat et al. (2026, ICML) are 2026 proceedings that I did not confirm this session.
