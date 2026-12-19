from src.downstream.twifil_ingestion import TwifilIngestion 
from src.downstream.twifil_cleaner import TwifilCleaner 
from configs.twifil_cleaner_config import TwifilCleanerConfig 
from configs.twifil_ingestion_config import TwifilIngestionConfig 
from configs.twifil_splitter_config import TwifilSplitterConfig 
from src.downstream.twifil_splitter import TwifilSplitter
from src.downstream.sentiment_finetuning import SentimentFineTuner
from configs.sentiment_finetuner_config import SentimentFineTuneConfig
from src.dadapt.dadapt_training import DAPTTrainer
from utils.loaders import load_yaml


if __name__ == "__main__": 
    config = load_yaml("configs/dapt_config.yaml")
    DAPTTrainer(config).run()
    results = SentimentFineTuner(SentimentFineTuneConfig()).initiate("alger-ia/dziribert" , f"base_s{42}" , seed=42)
    print(results)
    results = SentimentFineTuner(SentimentFineTuneConfig()).initiate("checkpoints/dapt" , f"dapt_s{42}" , seed=42)
    print(results)