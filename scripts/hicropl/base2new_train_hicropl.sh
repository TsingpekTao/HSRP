#!/bin/bash

#cd ../..

# custom config
DATA="/mnt/mlc1/liujunyuan/dataset/"
TRAINER=HiCroPL

DATASET=$1
SEED=$2

CFG=vit_b16_c2_ep50_batch32_16ctx
SHOTS=16
if [ "$DATASET" = "imagenet" ]; then
    CFG=vit_b16_c2_ep40_batch128_16ctx
else
    CFG=vit_b16_c2_ep50_batch32_16ctx
fi

DIR=/mnt/mlc1/zhangtao/output5/base2new23/train_base/shots_${SHOTS}/${TRAINER}/${DATASET}/seed${SEED}
if [ -d "$DIR" ]; then
    echo "Results are available in ${DIR}. Resuming..."
    python train.py \
    --root ${DATA} \
    --seed ${SEED} \
    --trainer ${TRAINER} \
    --dataset-config-file configs/datasets/${DATASET}.yaml \
    --config-file configs/trainers/${TRAINER}/${CFG}.yaml \
    --output-dir ${DIR} \
    DATASET.NUM_SHOTS ${SHOTS} \
    DATASET.SUBSAMPLE_CLASSES base
else
    echo "Run this job and save the output to ${DIR}"
    python train.py \
    --root ${DATA} \
    --seed ${SEED} \
    --trainer ${TRAINER} \
    --dataset-config-file configs/datasets/${DATASET}.yaml \
    --config-file configs/trainers/${TRAINER}/${CFG}.yaml \
    --output-dir ${DIR} \
    DATASET.NUM_SHOTS ${SHOTS} \
    DATASET.SUBSAMPLE_CLASSES base
fi