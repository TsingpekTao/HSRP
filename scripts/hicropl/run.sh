# Other possible dataset values includes [imagenet, caltech101, food101, dtd, ucf101, oxford_flowers, oxford_pets, fgvc_aircraft, stanford_cars, sun397, eurosat]
for dataset in imagenet caltech101 food101 dtd ucf101 oxford_flowers oxford_pets fgvc_aircraft stanford_cars sun397 eurosat
do
    # seed=1
    # trains and evaluates on base classes
    bash scripts/hicropl/base2new_train_hicropl.sh ${dataset} 1
    # evaluates on novel classes
    bash scripts/hicropl/base2new_test_hicropl.sh ${dataset} 1

    # seed=2
    # trains and evaluates on base classes
    bash scripts/hicropl/base2new_train_hicropl.sh ${dataset} 2
    # evaluates on novel classes
    bash scripts/hicropl/base2new_test_hicropl.sh ${dataset} 2

    # seed=3
    # trains and evaluates on base classes
    bash scripts/hicropl/base2new_train_hicropl.sh ${dataset} 3
    # evaluates on novel classes
    bash scripts/hicropl/base2new_test_hicropl.sh ${dataset} 3
done

for dataset in imagenet caltech101 food101 dtd ucf101 oxford_flowers oxford_pets fgvc_aircraft stanford_cars sun397 eurosat
do
    # prints averaged results for base classes
    python parse_test_res.py /mnt/mlc1/zhangtao/output5/base2new23/train_base/shots_16/HiCroPL/${dataset} --test-log
    # averaged results for novel classes
    python parse_test_res.py /mnt/mlc1/zhangtao/output5/base2new23/test_new/shots_16/HiCroPL/${dataset} --test-log
done