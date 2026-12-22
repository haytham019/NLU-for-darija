from src.dadapt.dadapt_training import DAPTTrainer
from utils.loaders import load_yaml

if __name__ == "__main__":
    DAPTTrainer(load_yaml("configs/dapt_config.yaml")).run()