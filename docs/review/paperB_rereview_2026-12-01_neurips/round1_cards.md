## Reviewer Configuration Cards

### Reviewer Configuration Card #1
**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Area chair for NeurIPS/ICML/ICLR in the generative-models area, with a focus on the empirical science of diffusion models (memorisation, generalisation, sampler analysis).
**Review Focus**:
  1. Whether "choosing early, landing late" is a significant finding for the ML audience beyond CIFAR-10 and EDM, and whether a 9-page version shows it in Figure 1 and the first two pages.
  2. The delta over hybrid samplers (Bertrand et al., Liu et al.) and collapse and speciation times (Biroli et al.), as the paper now states it.
  3. Whether the overlap with the companion paper is disclosed and acceptable under conference dual-submission rules.
**Will particularly care about**: Whether the conclusion is a model-level claim backed by enough models, seeds and datasets to convince a conference reviewer.
**Possible blind spots**: Details of the proof of the landing theorem.

### Reviewer Configuration Card #2
**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1 (Methodology)
**Identity Description**: Methodologist for empirical deep learning: intervention and ablation design, statistical reporting for per-sample readouts, reproducibility. Has reviewed for the NeurIPS Datasets & Benchmarks track.
**Review Focus**:
  1. Confounds of the swap protocol: the switch-level convention, the on-atom criterion d1/d2 < 1/3, and the different training recipes (subset models vs public model).
  2. Statistical adequacy: CIs, the single run per subset size, the missing replicate swaps (R7), and whether the robustness tables close the threshold questions.
  3. Reproducibility: compute, checkpoints, released per-sample outputs, and whether the claimed numbers can be recomputed.
**Will particularly care about**: Whether "at least 83%" and "lands half from σ ≈ 0.5" survive other seeds, thresholds and training recipes.
**Possible blind spots**: Theoretical novelty.

### Reviewer Configuration Card #3
**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2 (Domain)
**Identity Description**: Diffusion-theory researcher with a statistical-physics background: speciation and collapse times, the empirical-optimal score and generalisation, error analysis of denoisers along the trajectory.
**Review Focus**:
  1. Soundness and novelty of the landing theorem (relative error, radial ratio), and its link to the Heun contraction analysis.
  2. Whether collapse-time theory (Biroli–Mézard and later work) already predicts "image chosen at medium noise", and what the paper adds to it.
  3. Whether the paper is honest that its measurements are compatible with the theorem but do not test it.
**Will particularly care about**: Whether the theorem is needed for the paper's message, or is a separate result.
**Possible blind spots**: Practical relevance and experimental scale.

### Reviewer Configuration Card #4
**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3 (Cross-disciplinary / practical)
**Identity Description**: Researcher in generative-model safety and privacy: extraction attacks (Carlini et al. 2023), copy detection and replication measurement (Somepalli et al.), mitigation at sampling time.
**Review Focus**:
  1. Whether "choosing early, landing late" leads to a mitigation or a detector a deployer could use, and whether the implications are labelled as hypotheses.
  2. Whether the findings transfer to latent and text-to-image diffusion, where copying matters in practice.
  3. Whether the comparison with the nearest-neighbour detector is fair, and what "not a better detector" means for practice.
**Will particularly care about**: The distance from the CIFAR-10 class-conditional setting to the systems whose copying is a real concern.
**Possible blind spots**: Mathematical depth.

(Fifth seat: the fixed Devil's Advocate, not configured by card.)

