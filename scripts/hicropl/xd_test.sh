#!/bin/bash


# custom config
DATA="/mnt/mlc1/liujunyuan/dataset/"
TRAINER=HiCroPL

DATASET=$1
SEED=$2

CFG=vit_b16_c2_ep5_batch32_2ctx_cross_datasets
SHOTS=16


DIR=/mnt/mlc1/zhangtao/output5/evaluation/${TRAINER}/${CFG}_${SHOTS}shots/${DATASET}/seed${SEED}
if [ -d "$DIR" ]; then
    echo "Results are available in ${DIR}. Skip this job"
else
    echo "Run this job and save the output to ${DIR}"

    python train.py \
    --root ${DATA} \
    --seed ${SEED} \
    --trainer ${TRAINER} \
    --dataset-config-file configs/datasets/${DATASET}.yaml \
    --config-file configs/trainers/${TRAINER}/${CFG}.yaml \
    --output-dir ${DIR} \
    --model-dir /mnt/mlc1/zhangtao/output5/imagenet/${TRAINER}/${CFG}_${SHOTS}shots/seed${SEED} \
    --load-epoch 5 \
    --eval-only
fi