def get_dataset_specified_config(dataset):
    """Get dataset specific."""
    cfg = {
        "ImageNet": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 6,
            # "TRAINER.HICROPL.N_CTX": 4,
            # "TRAINER.W": 8.0,
        },
        "Caltech101": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 9,
            "TRAINER.HICROPL.LAMBD": 2.0,
            # "TRAINER.HICROPL.N_CTX": 4,
        },
        "OxfordPets": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 8,
            "TRAINER.HICROPL.LAMBD": 6.0,
            # "TRAINER.HICROPL.N_CTX": 4,
        },
        "StanfordCars": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 9,
            "TRAINER.HICROPL.LAMBD": 10.0,
        },
        "OxfordFlowers": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 10,
            "TRAINER.HICROPL.CROSS_LAYER": 6,
            "TRAINER.HICROPL.LAMBD": 8.0,
        },
        "Food101": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 6,
            "TRAINER.HICROPL.LAMBD": 20.0,
        },
        "FGVCAircraft": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 6,
            "TRAINER.HICROPL.LAMBD": 4.0,
        },
        "SUN397": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 6,
            "TRAINER.HICROPL.LAMBD": 6.0,
        },
        "DescribableTextures": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 8,
            "TRAINER.HICROPL.LAMBD": 12.0,
        },
        "EuroSAT": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 6,
            "TRAINER.HICROPL.LAMBD": 20.0,
            "TRAINER.HICROPL.N_CTX": 8,
        },
        "UCF101": {
            "TRAINER.HICROPL.PROMPT_DEPTH": 12,
            "TRAINER.HICROPL.CROSS_LAYER": 9,
            "TRAINER.HICROPL.LAMBD": 12.0,
        },
        "ImageNetA": {
            "TRAINER.AFsCo.PROMPT_DEPTH": 12,
            "TRAINER.AFsCo.N_CTX": 4,
            "TRAINER.W": 8.0,
        },
        "ImageNetR": {
            "TRAINER.AFsCo.PROMPT_DEPTH": 12,
            "TRAINER.AFsCo.N_CTX": 4,
            "TRAINER.W": 8.0,
        },
        "ImageNetSketch": {
            "TRAINER.AFsCo.PROMPT_DEPTH": 12,
            "TRAINER.AFsCo.N_CTX": 4,
            "TRAINER.W": 8.0,
        },
        "ImageNetV2": {
            "TRAINER.AFsCo.PROMPT_DEPTH": 12,
            "TRAINER.AFsCo.N_CTX": 4,
            "TRAINER.W": 8.0,
        },
    }.get(dataset, {})

    return " ".join([f"{k} {v}" for k, v in cfg.items()]).split(" ")
