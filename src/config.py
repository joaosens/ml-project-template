import yaml 
from pathlib import Path 
from typing import Any, Dict

def load_config(config_path: str)-> Dict [str,Any]:
    path = Path(config_path)
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    with open(path, "r") as file:
            config = yaml.safe_load(file)
    if config is None: 
        raise ValueError(f"Config file is empty or invalid.")
    if not "training" in config:
        raise ValueError(f"Missing 'training' in section.")
    if not "test_size" in config["training"]:
        raise ValueError(f"Missing 'training.test_size' in section.")
    if not "random_state" in config["training"]:
        raise ValueError(f"Missing 'training.random_state' in section.") 
    if not 0 < config["training"]["test_size"] < 1:
        raise ValueError(f"'training.test_size' must be a value between in 0 and 1.")
    if not isinstance(config["training"]["test_size"], float):
        raise TypeError(f"'training.test_size' must be a float.")
    random_state = config["training"].get("random_state")
    if not isinstance(random_state, int):
        raise TypeError(f"'training.random_state' must be a integer.")
    if not "model" in config:
        raise ValueError(f"Missing 'model' in section.")
    if not "type" in config["model"]:
        raise ValueError(f"Missing 'model.type' in section.")        
    return config 
    