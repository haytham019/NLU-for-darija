import pandas as pd
from configs.twifil_ingestion_config import TwifilIngestionConfig 
from sklearn.model_selection import train_test_split 
from src.logger import logging 
import os 

class TwifilIngestion: 
    def __init__(self , config: TwifilIngestionConfig): 
        self.config = config 

    def initiate(self): 
        df = pd.read_parquet(self.config.parquet_url)
        df = df[[self.config.input_name , self.config.target_name]]
        logging.info(f"Dataframe Columns: {df.columns} , shape of the dataframe: {df.shape}") 
        os.makedirs(os.path.dirname(self.config.raw_data_path) , exist_ok=True)
        df.to_csv(self.config.raw_data_path , index=False)
        logging.info("Data Ingestion done successfully!")
        
        
if __name__ == "__main__": 
    TwifilIngestion(TwifilIngestionConfig()).initiate()