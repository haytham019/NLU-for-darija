from src.downstream.sentiment_finetuning import SentimentFineTuner
from configs.sentiment_finetuner_config import SentimentFineTuneConfig

MODELS = {
    "base" : "alger-ia/dziribert",
    "dapt" : "checkpoints/dapt"
}

if __name__ == "__main__":
    for seed in [42, 43, 44, 45, 46]:
        for name, path in MODELS.items():
            tuner = SentimentFineTuner(SentimentFineTuneConfig())
            results = tuner.initiate(path, f"{name}_final_s{seed}", seed=seed)
            print(results)