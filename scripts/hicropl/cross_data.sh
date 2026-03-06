# seed=1
bash scripts/hicropl/xd_train.sh imagenet 1
# seed=2
bash scripts/hicropl/xd_train.sh imagenet 2
# seed=3
bash scripts/hicropl/xd_train.sh imagenet 3

for SEED in 1 2 3
do
    bash scripts/hicropl/xd_test.sh caltech101 ${SEED}
    bash scripts/hicropl/xd_test.sh oxford_pets ${SEED}
    bash scripts/hicropl/xd_test.sh stanford_cars ${SEED}
    bash scripts/hicropl/xd_test.sh oxford_flowers ${SEED}
    bash scripts/hicropl/xd_test.sh food101 ${SEED}
    bash scripts/hicropl/xd_test.sh fgvc_aircraft ${SEED}
    bash scripts/hicropl/xd_test.sh sun397 ${SEED}
    bash scripts/hicropl/xd_test.sh dtd ${SEED}
    bash scripts/hicropl/xd_test.sh eurosat ${SEED}
    bash scripts/hicropl/xd_test.sh ucf101 ${SEED}
    bash scripts/hicropl/xd_test.sh imagenetv2 ${SEED}
    bash scripts/hicropl/xd_test.sh imagenet_sketch ${SEED}
    bash scripts/hicropl/xd_test.sh imagenet_a ${SEED}
    bash scripts/hicropl/xd_test.sh imagenet_r ${SEED}
done

for dataset in caltech101 food101 dtd ucf101 oxford_flowers oxford_pets fgvc_aircraft stanford_cars sun397 eurosat imagenetv2 imagenet_sketch imagenet_a imagenet_r
do
    python parse_test_res.py /mnt/mlc1/zhangtao/output5/evaluation/HiCroPL/vit_b16_c2_ep5_batch32_2ctx_cross_datasets_16shots/${dataset} --test-log
done

python parse_test_res.py /mnt/mlc1/zhangtao/output5/imagenet/HiCroPL/vit_b16_c2_ep5_batch32_2ctx_cross_datasets_16shots --test-log