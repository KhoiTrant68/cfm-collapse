# E0: reproducibility check on lab09 (2026-12-01)

Rerun of the stored swap `results/n3_followup_sub500_20261111/swap_sub500` (500-image model, seed 0, n = 500,
18 Heun steps) with the same script (`revision_wip/paperB_gpu_bundle/scripts/mechanism/n3_swap.py`, identical to
`scripts/mechanism/n3_swap.py`) on lab09, GPU 6 (H100 80GB), torch 2.12.1+cu126. Original run: A30 on jovyan.
Checkpoints and index files checked against SHA256SUMS. Output: `e0_sub500s0_seed0/` (68.7 s; stored run 262.7 s).

- Learned and exact endpoints: same nearest training image for all 500 samples; distances agree to ~1e-4 (median 5e-5).
- Every swap level except s = 5: all nearest-image indices identical; every table entry identical to 3 decimals.
- s = 5, net->exact: 1 of 500 samples (index 435, class 8) lands on another training image (33 instead of 10;
  both on-atom). =L moves 0.928 -> 0.926; all other entries unchanged. This sample sits near a tie at the swap time,
  where float differences between GPUs decide.

Verdict: reproduces. The new runs can be pooled with the A30 runs; report the hardware in the Compute paragraph.
