#!/usr/bin/env bash
# E3 of paper B (panel 2026-12-03): seen-fold spread for the public model (R9), a deduplicated unseen reference (S6),
# hand-over distances of every exact->net swap (S7) and endpoints for a feature-space copy check (R13).
# One GPU, one run after another (about 1-3 min per run). Finished runs are skipped, so the script can be restarted.
#
#   source /mnt/data/khoitm8/env.sh      # GPU 6 on lab09
#   PYTHON=/mnt/data/khoitm8/envs/bench/bin/python bash scripts/mechanism/run_paperB_e3.sh
set -uo pipefail
PYTHON=${PYTHON:-python}
M=/mnt/data/khoitm8/models/edm
EDM_REPO=${EDM_REPO:-/mnt/data/khoitm8/third_party/edm}
CIFAR_ROOT=${CIFAR_ROOT:-/mnt/data/khoitm8/datasets/cifar10}
PUBLIC=${PUBLIC:-$M/edm-cifar10-32x32-cond-vp.pkl}
S=$M/subsets/results
SUB500S0=$S/n3_edm_sub500_20261115/train_sub500_s0/00000-cifar10_sub500_s0-cond-ddpmpp-edm-gpus1-batch128-fp32/network-snapshot-010000.pkl
SUB500S1=$S/n3_edm_sub500s1_20261117/train_sub500_s1/00000-cifar10_sub500_s1-cond-ddpmpp-edm-gpus1-batch128-fp32/network-snapshot-010000.pkl
SUB2000=$S/n3_edm_sub2000_20261117/train_sub2000_s0/00000-cifar10_sub2000_s0-cond-ddpmpp-edm-gpus1-batch128-fp32/network-snapshot-010000.pkl
SUB1000=$S/n3_edm_timing_20261110/train_sub1000_s0/00002-cifar10_sub1000_s0-cond-ddpmpp-edm-gpus1-batch128-fp32/network-snapshot-000500.pkl
I=$M/subsets/data/edm_subsets
E1=results/paperB_20261201/reference_sets
OUT=${OUT:-results/paperB_20261203}
REF=$OUT/reference_sets
export PYTHONPATH=.
mkdir -p "$OUT"

step () {  # name command...
  local name=$1; shift
  [ -f "$OUT/$name/swap_per_sample.npz" ] && { echo "[$name] done before"; return 0; }
  echo "[$name] start $(date -u +%F' '%H:%M)"
  "$@" --out "$OUT/$name" > "$OUT/$name.log" 2>&1 && echo "[$name] ok $(date -u +%H:%M)" \
    || echo "[$name] FAILED, see $OUT/$name.log"
}
swap () { $PYTHON -u -m scripts.mechanism.n3_swap --edm-repo "$EDM_REPO" --cifar-root "$CIFAR_ROOT" --n-per-class 50 \
          --record-handover "$@"; }

[ -f "$REF/e3_reference_sets.json" ] || $PYTHON -m scripts.mechanism.prepare_e3 --cifar-root "$CIFAR_ROOT" --e1 "$E1" \
  --out "$REF" > "$OUT/prepare.log" 2>&1 || { echo "prepare FAILED, see $OUT/prepare.log"; exit 1; }

# Latent seed 0 throughout, as in E1. The seen/unseen runs repeat E1 with hand-over distances recorded.
step public_fold0   swap --network "$PUBLIC" --indices "$E1/public_seen1000_indices.npy" --save-endpoints
step public_unseen  swap --network "$PUBLIC" --data "$E1/cifar10_test.npz" --save-endpoints
step public_dedup   swap --network "$PUBLIC" --data "$REF/cifar10_test_dedup.npz"
for k in 1 2 3 4; do
  step public_fold$k swap --network "$PUBLIC" --indices "$REF/public_fold${k}_indices.npy"
done
step sub2000_seen     swap --network "$SUB2000"  --indices "$I/cifar10_sub2000_s0_indices.npy" --save-endpoints
step sub2000_unseen   swap --network "$SUB2000"  --indices "$E1/sub2000_disjoint_indices.npy" --save-endpoints
step sub500s0_seen    swap --network "$SUB500S0" --indices "$I/cifar10_sub500_s0_indices.npy"
step sub500s0_unseen  swap --network "$SUB500S0" --indices "$E1/sub500s0_disjoint_indices.npy"
step sub500s1_seen    swap --network "$SUB500S1" --indices "$I/cifar10_sub500_s1_indices.npy"
step sub500s1_unseen  swap --network "$SUB500S1" --indices "$E1/sub500s1_disjoint_indices.npy"
step sub1000_seen     swap --network "$SUB1000"  --indices "$I/cifar10_sub1000_s0_indices.npy"
step sub1000_unseen   swap --network "$SUB1000"  --indices "$E1/sub1000_disjoint_indices.npy"
echo COMPLETE > "$OUT/STATUS"; echo "all done: $OUT"
