#!/bin/bash

#cd ../..

# custom config
DATA="/mnt/mlc1/liujunyuan/dataset/"
TRAINER=HiCroPL

DATASET=$1
SEED=$2

if [ "$DATASET" = "imagenet" ]; then
    CFG=vit_b16_c2_ep40_batch128_16ctx
else
    CFG=vit_b16_c2_ep50_batch32_16ctx
fi
SHOTS=16
LOADEP=5
SUB=new


COMMON_DIR=shots_${SHOTS}/${TRAINER}/${DATASET}/seed${SEED}
MODEL_DIR=/mnt/mlc1/zhangtao/output5/base2new23/train_base/${COMMON_DIR}
DIR=/mnt/mlc1/zhangtao/output5/base2new23/test_${SUB}/${COMMON_DIR}
if [ -d "$DIR" ]; then
    echo "Evaluating model"
    echo "Results are available in ${DIR}. Resuming..."

    python train.py \
    --root ${DATA} \
    --seed ${SEED} \
    --trainer ${TRAINER} \
    --dataset-config-file configs/datasets/${DATASET}.yaml \
    --config-file configs/trainers/${TRAINER}/${CFG}.yaml \
    --output-dir ${DIR} \
    --model-dir ${MODEL_DIR} \
    --eval-only \
    DATASET.NUM_SHOTS ${SHOTS} \
    DATASET.SUBSAMPLE_CLASSES ${SUB}

else
    echo "Evaluating model"
    echo "Runing the first phase job and save the output to ${DIR}"

    python train.py \
    --root ${DATA} \
    --seed ${SEED} \
    --trainer ${TRAINER} \
    --dataset-config-file configs/datasets/${DATASET}.yaml \
    --config-file configs/trainers/${TRAINER}/${CFG}.yaml \
    --output-dir ${DIR} \
    --model-dir ${MODEL_DIR} \
    --eval-only \
    DATASET.NUM_SHOTS ${SHOTS} \
    DATASET.SUBSAMPLE_CLASSES ${SUB}
fi
