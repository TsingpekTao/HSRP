for dataset in caltech101 food101 oxford_flowers oxford_pets fgvc_aircraft stanford_cars sun397 ucf101 dtd eurosat
do
    # prints averaged results for base classes
    python parse_test_res.py /mnt/mlc1/zhangtao/output5/base2new23/train_base/shots_16/HiCroPL/${dataset} --test-log
    # averaged results for novel classes
    python parse_test_res.py /mnt/mlc1/zhangtao/output5/base2new23/test_new/shots_16/HiCroPL/${dataset} --test-log
done