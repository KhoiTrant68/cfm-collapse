#!/usr/bin/env bash
# Paper B, re-review 2026-12-07 (R7): confirmatory seen/unseen run on the public model, latent seed 2, 2000 latents.
# The margins are fixed beforehand in results/paperB_rr_20261207/PREREG.{json,md} (paperB_r7_prereg.py);
# this script refuses to start without them. Finished runs are skipped.
#
#   source /mnt/data/khoitm8/env.sh      # GPU 6 on lab09
#   PYTHON=/mnt/data/khoitm8/envs/bench/bin/python bash scripts/mechanism/run_paperB_r7.sh
set -uo pipefail
PYTHON=${PYTHON:-python}
M=/mnt/data/khoitm8/models/edm
EDM_REPO=${EDM_REPO:-/mnt/data/khoitm8/third_party/edm}
CIFAR_ROOT=${CIFAR_ROOT:-/mnt/data/khoitm8/datasets/cifar10}
PUBLIC=${PUBLIC:-$M/edm-cifar10-32x32-cond-vp.pkl}
E1=results/paperB_20261201/reference_sets
OUT=results/paperB_rr_20261207
export PYTHONPATH=.
[ -f "$OUT/PREREG.json" ] || { echo "no $OUT/PREREG.json: fix the margins first"; exit 1; }

step () {  # name command...
  local name=$1; shift
  [ -f "$OUT/$name/swap_per_sample.npz" ] && { echo "[$name] done before"; return 0; }
  echo "[$name] start $(date -u +%F' '%H:%M:%S)"
  "$@" --out "$OUT/$name" > "$OUT/$name.log" 2>&1 && echo "[$name] ok $(date -u +%H:%M:%S)" \
    || echo "[$name] FAILED, see $OUT/$name.log"
}
swap () { $PYTHON -u -m scripts.mechanism.n3_swap --edm-repo "$EDM_REPO" --cifar-root "$CIFAR_ROOT" --n-per-class 200 \
          --seed 2 --record-handover "$@"; }

step public_seen_s2   swap --network "$PUBLIC" --indices "$E1/public_seen1000_indices.npy"
step public_unseen_s2 swap --network "$PUBLIC" --data "$E1/cifar10_test.npz"
echo COMPLETE > "$OUT/STATUS"; echo "all done: $OUT"
