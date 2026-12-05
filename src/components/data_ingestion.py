import os 
import sys 
from configs.data_ingestion_config import DataIngestionConfig
import pandas as pd 
import pymongo 
import numpy as np 

class DataIngestion: 
    def __init__(self , data_ingestion_config: DataIngestionConfig): 
        try: 
            self.data_ingestion_config = data_ingestion_config 
        except Exception as e: 
            print(f"Something went wrong: {e}")

    def export_data_as_dataframe(self) -> pd.DataFrame:
        try: 

            db_name = self.data_ingestion_config.db_name 
            collection_name = self.data_ingestion_config.collection_name 
            collection = pymongo.MongoClient(self.data_ingestion_config.mongodb_uri)[db_name][collection_name]
            df = pd.DataFrame(list(collection.find()))
            if "_id" in df.columns.tolist(): 
                df = df.drop(columns=["_id"])
            
            return df 
        except Exception as e: 
            print(f"Something went wrong: {e}")
        
    def initiate(self): 
        df = self.export_data_as_dataframe()
        raw_data_path = os.path.dirname(self.data_ingestion_config.raw_data_path)
        os.makedirs(raw_data_path , exist_ok=True)
        df.to_csv(self.data_ingestion_config.raw_data_path, index=False , header=True) 
        print("Data ingestion is completed successfully!")
        return df 


if __name__ == "__main__": 
    data_ingestion_config = DataIngestionConfig()
    data_ingestion = DataIngestion(data_ingestion_config)
    data_ingestion.initiate()
