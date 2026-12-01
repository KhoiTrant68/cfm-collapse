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
trigger: "Practitioner-facing or broader-impact sentences that reach beyond the proved or measured regime without a scoping qualifier"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Reviewer identity: Peer Reviewer 3 (perspective seat). I work on privacy and data extraction for generative models, including membership inference and replication audits of image models. I read the paper from that side. I did not check proof details, which are outside my competence, and I make no venue-fit claim (criteria binding was unavailable).

Summary. The manuscript asks which sampler-side and training-side interventions can move the endpoints of the exact conditional flow-matching field off a finite training set. Its main messages for privacy readers are: (i) with strictly positive priors, label noise, positive mixtures, guidance schedules and any two-field combination only reweight the training records; (ii) only combining three or more fields, as in compositional conjunction, can produce blends; (iii) such a blend still leaks, because a_j = 2z - a_i; (iv) trained networks, including CIFAR-10 networks, do not follow the exact reference, and their off-support samples are not two-image blends. I find (i) and (ii) clearly framed and carefully scoped in most places. The paper is weaker where (iii) and (iv) meet, on the knowledge model, and in a few practitioner-facing and broader-impact sentences that state more than the theorems and measurements support. None of this threatens the mathematical core, so I score D4 as warn rather than block: each issue can be fixed by rescoping sentences and adding one short analysis.

### S1: Explicit exact-field scoping of the practice section
The "What this means in practice" bullets open by stating that they concern the exact field and that the trained image networks do not reach it. The Conclusion and Limitations repeat this. Theory papers in this area rarely put that boundary so clearly in front of practitioners.
**Evidence Anchor**: text: Section 1, What this means in practice "Our trained image networks do not reach it"

### S2: The blend-leakage remark is a useful correction to single-record replication criteria
Noting that a two-record midpoint counts as "new" under single-record extraction criteria, yet gives one record to anyone who holds the other, is a short and useful point for replication auditors. It deserves to be developed further (see W1 and W8).
**Evidence Anchor**: text: Section 1, third practice bullet "Single-record criteria such as"

### S3: Broader impact names auditor and adversary symmetry and dual use
The Broader impact statement says that computability of the returned record helps an adversary with the same knowledge as much as an auditor, and that the composition thresholds show which pairs of conditions blend which pairs of records. A paper like this should say both, and many do not.
**Evidence Anchor**: text: Broader impact statement "The results also have a dual use."

### S4: Negative learned-field results are reported, which limits overclaiming of practical risk
Section 7 and Table 4 report that standard velocity networks place at most 0.001 of the sources at the midpoint, and that the blend is recovered reliably only when the input is centred at a known tie. This keeps a reader from assuming that deployed compositional samplers produce exact-field blends.
**Evidence Anchor**: table: Table 4 (Section 7)

### W1: The R5 result ("off-support CIFAR samples are not two-image blends") does not fit the paper's own blend-leakage argument
**Problem**: Table 9 and Section 7 state that the off-support CIFAR-10 samples are "not two-image blends". The test, however, only checks closeness to pair midpoints and to the label average. The paper itself shows (Section 5.1, hard conditioning) that a fixed average of two fields produces weighted pair averages c a_i + (1-c) a_j, not only midpoints. Such points lie in the "hull" column, which holds 0.13 to 0.37 of the off-support samples, and that column cannot separate a weighted two-image combination from a combination of many of the 32 nearest images. The paper also labels samples off-support with the nearest-versus-second-nearest ratio of Yoon et al. This is a single-record criterion of the kind the practice section says misses blend leakage. A weighted pair combination with known c leaks a_j = (z - c a_i)/(1 - c) by the same algebra as 2z - a_i.
**Why it matters**: A privacy reader will take "not two-image blends" to mean these samples do not leak in the way the paper's own argument describes. The measurement does not support that reading. The paper argues that blends leak and then uses a midpoint-only test plus a single-record criterion to classify the trained-model samples.
**Suggestion**: Rename the result to what was measured ("not near pair midpoints"). Add a two-image test with a free weight: project each off-support sample onto the segment between each pair among its nearest images, and report the residual and the fitted c. Report how many hull-proximate samples are within the threshold of some pair segment. State in the practice section that the leakage status of the off-support trained-model samples is not assessed.
**Evidence Anchor**: table: Table 9 (Appendix E.1), caption and the "pair midpoint" and "hull" columns
**Severity**: Major
**Confidence**: 4 — core expertise: replication-audit criteria and similarity metrics for image models

### W2: Causal attribution about trained networks drawn from exact-field theory
**Problem**: The first practice bullet concludes that the reduction in copying reported for trained networks with randomised conditioning comes from the error of the learned field, "not from the knob". The theorems speak only about the exact field. In a trained model the knob changes the training objective, and with it the learned field and its error, so "learned-field error" and "the knob" are not separable causes. The cited study (Somepalli et al., 2023a) uses text-conditioned models, which the Limitations say are not tested. The paper's own CIFAR runs also show that trained networks do not follow the label-noise reference.
**Why it matters**: This is one of the four headline practitioner takeaways. A practitioner could read it as saying that label-noise style mitigations are ineffective, or that their effect is accidental and will vanish with better fits. The paper supports only the narrower claim that under the exact field the knob gives no support-level guarantee.
**Suggestion**: Rephrase along these lines: "under the exact field these knobs only reweight records, so any reduction observed in trained networks is not explained by a change in the exact field's support and may not persist as the fit improves". Drop the causal attribution.
**Evidence Anchor**: text: Section 1, first practice bullet "a reduction of copying in trained networks" ... "not from the knob"
**Severity**: Major
**Confidence**: 4 — core expertise: memorisation mitigations in trained diffusion models

### W3: "Guidance strengths used in practice exceed" the conjunction threshold is unsupported
**Problem**: The threshold w_c is exponentially small in the restricted log-odds B. For text-conditioned samplers, B is not defined, and no evidence is given about typical B or typical guidance in compositional use. The one image-scale check sets the bandwidth per pair so that B = 1 (w_c = 0.724). Trained networks place at most 0.001 of the sources at the midpoint in d ≤ 32.
**Why it matters**: Practitioners will read the sentence as saying that compositional samplers in use are past the blending threshold. That is a statement about practice which the paper neither proves nor measures.
**Suggestion**: Restrict the sentence to the exact field and the label-noise model, for example "for exact fields with confident conditions, the threshold is small", and point to Section 7 for the fact that trained networks did not reach the blend.
**Evidence Anchor**: text: Section 1, third practice bullet "guidance strengths used in practice exceed it"
**Severity**: Minor
**Confidence**: 4 — adjacent: deployment practice of guided samplers

### W4: Dual-use claim that stronger guidance concentrates the endpoint law is not proved
**Problem**: The Broader impact statement says that under the exact field, stronger guidance concentrates the endpoint law on fewer records, and from this that guidance may amplify extraction. The paper says elsewhere that the guided weights have no closed form. As far as I can find, no theorem establishes monotone concentration in w. The only support is a single illustration (Figure 2(b): 79% to 99.6% on one atom).
**Why it matters**: A dual-use statement presented as a property of the exact field will be quoted. It should be marked as an observation in specific configurations.
**Suggestion**: Rephrase as "in our configurations (Figure 2(b)) stronger guidance concentrated...", or prove a monotonicity statement. Keep the link to Jain et al. and Kim et al. as consistent evidence from trained models.
**Evidence Anchor**: text: Broader impact statement "concentrates the endpoint law on fewer records"
**Severity**: Minor
**Confidence**: 4 — reading of claim support; proof details outside my competence

### W5: The knowledge and access model is implicit and scattered
**Problem**: The privacy implications rely on different parties knowing different things, but the paper never states this in one place:
- Ranking records needs the training labels, h and the query.
- Exploiting a blend needs one record a_i and knowing that z is a two-record midpoint of a known pair.
- Producing a conjunction needs sampler-level control over which fields are combined and with what weights.
- Under the exact field, plain query access already returns training records.

In the CIFAR inpainting experiment, the label is the top half of the training image (Appendix E.1). An adversary who "holds the labels" therefore already holds half of every record, and the leakage at stake is the bottom half. This changes how the "auditor or adversary who holds them" sentence should be read.
**Why it matters**: Without an explicit knowledge model, readers from privacy cannot tell which statements are extraction results, which are attribution results (which record), and which are reconstruction results (blend inversion). They also cannot judge how strong the assumed adversary is.
**Suggestion**: Add a short paragraph or table (party × knows labels / h / some records / field or weights access / query access) and map each practice bullet to a row. State explicitly that in the inpainting setting the labels are partial records.
**Evidence Anchor**: absence: Sections 1, 3, 8 and Broader impact statement — expected an explicit knowledge and access model for auditor and adversary; checked Introduction practice bullets, Setup and notation, Limitations, Broader impact statement, Appendix E.1
**Severity**: Minor
**Confidence**: 5 — core expertise: threat modelling for membership and extraction

### W6: The endpoint-noise recovery rate in the practice section is not established
**Problem**: The practice section says that M repeated queries recover the source record of the smoothed bootstrap to an error of order rho over the square root of M. Proposition D.1 gives the endpoint law as a mixture over records with weights p_i(y). Repeated queries at one condition therefore return different records, and averaging them gives the mixture mean, not a record. Recovery needs a clustering step that works only when rho is small relative to atom separation. Appendix D states only that the nearest atom recovers the source "with high probability" for small noise. I could not find the rate derived anywhere.
**Why it matters**: This is the one place where the paper tells practitioners how fragile a candidate defence is. As stated, it is a heuristic presented as a result.
**Suggestion**: Either derive the rate with the clustering condition made explicit, or phrase it qualitatively and cite the averaging argument as heuristic.
**Evidence Anchor**: text: Section 1, first practice bullet "whose source record M repeated queries recover to error of order"
**Severity**: Minor
**Confidence**: 3 — adjacent: privacy of noise-based defences; derivation not checked in detail

### W7: Figure 6 cites theorem numbers that do not exist in the manuscript
**Problem**: The right column of Figure 6(a) attributes the zero probabilities to "Thm 4.4", "Cor 5.5", "Prop 5.4, Thm 5.6", "Cor 5.7", "Prop 5.13(b)" and "Thm 5.8(b)". The text numbers these results Theorem 4.2, Theorem 5.1, Theorem 5.3 and Proposition 5.6, and contains no Corollary 5.x.
**Why it matters**: Figure 6 is the figure practitioners will use to look up recipes, and the stale labels send them to nonexistent results.
**Suggestion**: Regenerate the figure with the current numbering.
**Evidence Anchor**: figure: Figure 6(a), right column theorem labels
**Severity**: Minor
**Confidence**: 5 — direct comparison of the figure labels with the theorem headers

### W8: The blend-leakage argument is stated only for the exact two-atom midpoint
**Problem**: The algebra a_j = 2z - a_i assumes that z is exactly the midpoint, that the partner pair is known, and that the blend involves two records. The paper's blends also include triangle centres and simplex circumcentres (Figure 2(c), Theorem 5.5), where inversion needs K - 1 records and the barycentric weights. For approximate samples from a trained model, the error in z is doubled in the recovered record.
**Why it matters**: A one-line leakage argument in a practice bullet will be generalised by readers. Its conditions decide whether a blend is a full reconstruction risk or a weaker attribute leak.
**Suggestion**: Add one sentence giving the general K-record form and its knowledge requirement, and say that approximate blends give approximate reconstructions with amplified error.
**Evidence Anchor**: text: Section 1, third practice bullet "call a blend new, yet the midpoint z of"
**Severity**: Minor
**Confidence**: 4 — core expertise: reconstruction attacks from partial information

Assumption audit. The main implicit assumption that matters for practice is that "labels" with strictly positive Gaussian kernels are a good model of how practitioners condition and compose. For text prompts, the common-support and positivity assumptions, and the meaning of B, are not obvious. The Limitations acknowledge this for compositional samplers, but the practice bullets and Table 3 use prompt language ("negative prompt", "positive prompt for a"). I would ask the authors to add one sentence where Table 3 is introduced, saying that prompts are modelled as labels with positive priors.

Cross-disciplinary connections. The leakage-of-blends point connects directly to the reconstruction literature on mixup-style and averaged releases, and to replication metrics that go beyond nearest-neighbour ratios (for example, segment- or subspace-based similarity). Citing one or two works from that line would make the W1 analysis easy to frame.

Questions for authors.
1. For the CIFAR off-support samples, what fraction lies within the threshold of some segment between two of its nearest training images, with a free weight?
2. Who do you take to hold the training labels in a deployed setting? Should the inpainting result be read as a half-record-known adversary?
3. Is concentration of the guided endpoint law in w provable for the exact field, or is it only observed?
