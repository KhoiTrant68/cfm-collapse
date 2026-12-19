### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Researcher in the theory and practice of diffusion and flow-matching models, working on memorisation versus generalisation of the empirical optimum and on classifier-free guidance and compositional generation; trains such models and designs controlled experiments on them.
**Review Focus**:
  1. Check the positioning against the closest prior results on the exact empirical field and on guidance (Wan et al. 2025; Liu & Zuazua 2025, 2026; Jiang & Ma 2026; Azangulov et al. 2026; Biroli et al. 2024; Bertrand et al. 2025; Cai et al. 2026; Pierret et al. 2026), and whether any closely related work is missing [§2; App. A.2; App. C.1].
  2. Check whether Table 1 places classifier-free guidance as trained in practice (condition dropout, shared class or text labels) correctly among the three regimes, and whether the text says which results apply to it [Table 1; §1; §5.5; App. B.3; App. C.1, p. 37; App. A.1, pp. 16–17; Impact Statement].
  3. Check whether the composition literature (Liu et al. 2022; Du et al. 2023; Bradley et al. 2025; Skreta et al. 2025a, 2025b) is represented correctly, including the claim that the blends belong to the score-sum conjunction and not to the product of experts [§2; §5.5; App. A.2].
  4. Check the design of the learned-field experiments: architectures, the oracle input asinh(tx/ε²) centred at a known tie, the number of seeds, dimension d ≤ 2, and whether the reported spreads support the statements in §7 [§7; Table 2; App. A.4; App. F.2, pp. 83–85; Tables 20–21; Figure 6].
**Will particularly care about**: Whether the gap between the exact field and trained networks, which the paper reports itself, limits what the results say about memorisation in practice.
**Possible blind spots**: May not check the proofs line by line; may not weigh the privacy framing.
