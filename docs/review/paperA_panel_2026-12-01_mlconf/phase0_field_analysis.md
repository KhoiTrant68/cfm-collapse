# Field Analysis Report: paper A (target: ICLR / ICML / NeurIPS)

Status: Phase 0. The Reviewer Configuration Cards below wait for the author's confirmation; no reviewer seat has run.

## Paper basic information
- **Title**: Which Interventions Keep a Conditional Flow on Its Training Set?
- **Abstract length**: about 183 words
- **Full text**: about 48,000 words, 75 pages. The main text ends on p. 20 (TMLR single-column style).
- **References**: 81 bib entries

## Field analysis

| Dimension | Result |
|---|---|
| Primary discipline | Theory of generative models: endpoints of the exact (empirical-optimal) conditional flow-matching field |
| Secondary disciplines | Dynamical systems / ODE theory (basins, invariant manifolds); compositional generation and guidance; memorisation of diffusion models |
| Research paradigm | Theoretical analysis, with numerical verification |
| Methodology type | Proofs (almost-sure endpoint theorems, a spectral criterion); exact-field numerics in d ≤ 32; learned-network experiments in low dimensions; CIFAR-10 pair instances |
| Target tier | Author-named set: ICLR, ICML, NeurIPS (top ML conferences). No single venue, CFP or track is confirmed, so `criteria_binding_unavailable`: the panel reviews against general top-conference standards (novelty, significance, soundness, clarity, a self-contained 8–9-page main text), not against one venue's CFP. |
| Paper maturity | Pre-submission for TMLR, after two review rounds. For a conference it is a **format mismatch**: the main text is about 20 pages against an 8–9-page limit. |

## Venue observations (field-general; to be checked against each CFP)
- Main-text limits are about 9 pages for ICLR and NeurIPS and about 8 for ICML, plus an unlimited appendix. Paper A must cut about 55% of its main text.
- Paper A and paper B share Props 3.1–3.2 and Thm 3.3. If both go to conferences in overlapping review periods, the dual-submission and overlap rules of each venue apply.

## Reviewer Configuration Cards

### Reviewer Configuration Card #1
**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Area chair for top ML conferences (ICML/NeurIPS/ICLR), in the probabilistic-methods and generative-model theory area. Has handled papers on diffusion memorisation and the closed-form (empirical-optimal) score.
**Review Focus**:
  1. Whether a 9-page version carries one clear, significant result for an ML audience: why the endpoints of the exact field under guidance, label noise and composition matter to people who use these tools.
  2. The delta over the closest work (Wan et al. 2025, Baptista et al., Azangulov et al., the closed-form diffusion line), as it reads in the first two pages.
  3. Whether the work fits a conference at all, or whether its weight (23 proofs, 75 pages) makes it a journal paper. If it fits, which theorems must stay in the main text.
**Will particularly care about**: Whether the main text is self-contained after the cut, and whether the conclusion "two fields only reweight, three fields can blend" survives as a headline that ML readers find surprising.
**Possible blind spots**: Correctness inside the long proofs.

### Reviewer Configuration Card #2
**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1 (Methodology)
**Identity Description**: Applied mathematician in ODE dynamics and measure transport: basins of attraction, Lyapunov–Perron and invariant-manifold arguments, almost-sure statements for flows with singular drift. Also checks numerical continuation and basin-estimation protocols.
**Review Focus**:
  1. Soundness of the main theorems (posmix, twofields, composition, spectral) and of their hypotheses: the singularity at t → 1, regularity near atoms, the genericity conditions.
  2. Whether the numerics actually test the theorems: solver tolerance, basin estimation, and the move from d ≤ 32 to CIFAR-10 pairs.
  3. Whether the learned-network experiments (cfm_v, cfm_x, d = 8/32) are adequately controlled, and whether the conclusions are scoped to what was run.
**Will particularly care about**: Hidden assumptions that make a.s. statements fail in boundary cases, such as ties of measure zero that a sampler can still reach.
**Possible blind spots**: How significant the result is for ML practice.

### Reviewer Configuration Card #3
**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2 (Domain)
**Identity Description**: Researcher in diffusion and flow-matching generalisation versus memorisation and in compositional generation: classifier-free guidance theory, product-of-experts composition, the creativity and locality explanations of 2024–2026.
**Review Focus**:
  1. Whether the 2024–2026 literature is complete. In particular, guidance-theory papers, composition-failure analyses, and locality or creativity accounts (Kamb & Ganguli; Niedoba et al.) that may already predict or contradict the blend result.
  2. Whether the "exact field" idealisation is the right object for current debates, and whether the paper says clearly what it implies for trained models.
  3. Whether the novelty claims are positioned correctly against hybrid and closed-form samplers.
**Will particularly care about**: Whether some known result already contains "a signed three-field combination can blend", for example negative prompts or guidance against an average.
**Possible blind spots**: Proof details.

### Reviewer Configuration Card #4
**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3 (Cross-disciplinary / practical)
**Identity Description**: Researcher in privacy and copyright of generative models: training-data extraction, memorisation audits, data attribution, differentially private generative training.
**Review Focus**:
  1. Whether "which interventions keep the sampler on its training set" gives practitioners a usable rule for copy risk, or only a statement about an idealised field.
  2. Whether the spectral test and the blend condition can be checked on a real model, and what a deployer should do with them.
  3. Whether the framing overstates relevance to copyright and privacy relative to what is proved.
**Will particularly care about**: The gap between exact-field theorems and trained-model behaviour; whether the limitations say this plainly.
**Possible blind spots**: Mathematical depth.

(Fifth seat: the fixed Devil's Advocate, not configured by card.)

## Review strategy recommendations
- The panel should judge the paper as it would read **after** a cut to 9 pages: which results the main text must keep, and whether the result still stands without the proofs.
- Expected tension: R1 (soundness) against the Journal-Fit Reviewer (fit and significance). Tension between R2 and R3 on whether the exact field is the right object.
