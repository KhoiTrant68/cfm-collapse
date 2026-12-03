#!/usr/bin/env bash
# E5 of paper B (panel 2026-12-03, R6 and R10): two new class-conditional EDM models with the subset recipe
# (ddpmpp, batch 128, fp32, no augmentation, 10 Mimg, EDM defaults otherwise), as scripts/infra/server_n3_edm.sh:
#   sub50000_s0  all 50000 CIFAR-10 training images (R6: the public model's data with the subset recipe)
#   sub2000_s1   a second 2000-image model, subset seed = training seed = 1 (R10: a replicate of the 2000-image model)
# Both train at the same time on one GPU (~21 GB each). Restartable: a run resumes from its last training state.
# Checkpoints go to $MODELS_OUT (not the repository).
#
#   GPU=0 PYTHON=/mnt/data/khoitm8/envs/bench/bin/python bash scripts/mechanism/run_paperB_e5_train.sh
set -uo pipefail
GPU=${GPU?set GPU}
PYTHON=${PYTHON:-python}
ROOT=$(pwd)
EDM_REPO=${EDM_REPO:-/mnt/data/khoitm8/third_party/edm}
CIFAR_ROOT=${CIFAR_ROOT:-/mnt/data/khoitm8/datasets/cifar10}
MODELS_OUT=${MODELS_OUT:-/mnt/data/khoitm8/models/edm/subsets_e5}
DURATION=${DURATION:-10}
export CUDA_VISIBLE_DEVICES=$GPU PYTHONPATH=$ROOT
mkdir -p "$MODELS_OUT/data" "$MODELS_OUT/logs"

train () {  # n seed
  local n=$1 seed=$2 name=sub$1_s$2
  local zip=$MODELS_OUT/data/cifar10_sub${n}_s${seed}.zip tdir=$MODELS_OUT/train_$name
  [ -f "$zip" ] || $PYTHON -m scripts.mechanism.make_edm_cifar_subset --cifar-root "$CIFAR_ROOT" --n "$n" --seed "$seed" \
    --out "$MODELS_OUT/data" || return 1
  [ -f "$tdir/DONE" ] && { echo "[$name] trained before"; return 0; }
  mkdir -p "$tdir"
  local resume=() st_file
  st_file=$(ls "$tdir"/*/training-state-*.pt 2>/dev/null | sort | tail -1)
  [ -n "$st_file" ] && resume=(--resume "$st_file")
  echo "[$name] training ${DURATION} Mimg from $(date -u +%F' '%H:%M) ${resume[*]}"
  (cd "$EDM_REPO" && $PYTHON -m torch.distributed.run --standalone --nproc_per_node=1 --master_port $((29500 + seed + n % 97)) \
      "$ROOT/scripts/infra/edm_train_compat.py" \
      --outdir "$tdir" --data "$zip" --cond 1 --arch ddpmpp --batch 128 --augment 0 \
      --duration "$DURATION" --snap 50 --dump 100 --seed "$seed" "${resume[@]}") \
    > "$MODELS_OUT/logs/train_$name.log" 2>&1 && touch "$tdir/DONE" && echo "[$name] done $(date -u +%F' '%H:%M)" \
    || echo "[$name] FAILED, see $MODELS_OUT/logs/train_$name.log"
}

train 50000 0 &
train 2000 1 &
wait
echo COMPLETE > "$MODELS_OUT/STATUS"
