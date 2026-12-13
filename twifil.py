from src.downstream.twifil_ingestion import TwifilIngestion 
from src.downstream.twifil_cleaner import TwifilCleaner 
from configs.twifil_cleaner_config import TwifilCleanerConfig 
from configs.twifil_ingestion_config import TwifilIngestionConfig 
from configs.twifil_splitter_config import TwifilSplitterConfig 
from src.downstream.twifil_splitter import TwifilSplitter

if __name__ == "__main__": 
    TwifilIngestion(TwifilIngestionConfig()).initiate()
    TwifilCleaner(TwifilCleanerConfig()).initiate()
    TwifilSplitter(TwifilSplitterConfig()).initiate()