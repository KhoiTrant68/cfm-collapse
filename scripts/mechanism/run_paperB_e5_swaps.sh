#!/usr/bin/env bash
# E5 swaps (panel 2026-12-03, R6 and R10): seen/unseen swaps on the two models of run_paperB_e5_train.sh, with the
# protocol of run_paperB_e3.sh (latent seed 0, 50 per class, hand-over recorded).
#   sub50000_s0  seen: 1000 training images per class (the public model's fold 0); unseen: the CIFAR-10 test set
#   sub2000_s1   seen: its own 2000-image subset; unseen: 2000 training images outside it (seed 1)
#
#   GPU=0 PYTHON=/mnt/data/khoitm8/envs/bench/bin/python bash scripts/mechanism/run_paperB_e5_swaps.sh
set -uo pipefail
GPU=${GPU?set GPU}
PYTHON=${PYTHON:-python}
EDM_REPO=${EDM_REPO:-/mnt/data/khoitm8/third_party/edm}
CIFAR_ROOT=${CIFAR_ROOT:-/mnt/data/khoitm8/datasets/cifar10}
M=${MODELS_OUT:-/mnt/data/khoitm8/models/edm/subsets_e5}
E1=results/paperB_20261201/reference_sets
OUT=${OUT:-results/paperB_e5_20261204}
export CUDA_VISIBLE_DEVICES=$GPU PYTHONPATH=.
mkdir -p "$OUT/reference_sets"

snap () { ls "$M"/train_$1/*/network-snapshot-*.pkl | sort | tail -1; }
NET50K=$(snap sub50000_s0); NET2K=$(snap sub2000_s1)
IND2K=$M/data/cifar10_sub2000_s1_indices.npy
[ -f "$OUT/reference_sets/sub2000s1_disjoint_indices.npy" ] || $PYTHON - "$IND2K" "$OUT/reference_sets/sub2000s1_disjoint_indices.npy" <<'EOF'
import sys, numpy as np, torchvision
sub = np.load(sys.argv[1]); lab = np.asarray(torchvision.datasets.CIFAR10(root="/mnt/data/khoitm8/datasets/cifar10", train=True).targets)
rng = np.random.default_rng(1)
dis = np.sort(np.concatenate([rng.choice(np.setdiff1d(np.where(lab == c)[0], sub), 200, replace=False) for c in range(10)]))
assert not set(dis) & set(sub); np.save(sys.argv[2], dis); print(len(dis))
EOF
echo "{\"sub50000_s0\": \"$NET50K\", \"sub2000_s1\": \"$NET2K\"}" > "$OUT/networks.json"

step () {
  local name=$1; shift
  [ -f "$OUT/$name/swap_per_sample.npz" ] && { echo "[$name] done before"; return 0; }
  echo "[$name] start $(date -u +%H:%M)"
  "$@" --out "$OUT/$name" > "$OUT/$name.log" 2>&1 && echo "[$name] ok" || echo "[$name] FAILED"
}
swap () { $PYTHON -u -m scripts.mechanism.n3_swap --edm-repo "$EDM_REPO" --cifar-root "$CIFAR_ROOT" --n-per-class 50 \
          --record-handover "$@"; }
step sub50000_seen    swap --network "$NET50K" --indices "$E1/public_seen1000_indices.npy"
step sub50000_unseen  swap --network "$NET50K" --data "$E1/cifar10_test.npz"
step sub2000s1_seen   swap --network "$NET2K"  --indices "$IND2K"
step sub2000s1_unseen swap --network "$NET2K"  --indices "$OUT/reference_sets/sub2000s1_disjoint_indices.npy"
echo COMPLETE > "$OUT/STATUS"
