import pandas as pd 
from src.logger import logging 
from configs.twifil_cleaner_config import TwifilCleanerConfig 
import os 
from utils.normalizers import clean , space_emojis

class TwifilCleaner: 
    def __init__(self , twifil_cleaner_config: TwifilCleanerConfig): 
        self.twifil_cleaner_config = twifil_cleaner_config 

    def _clean(self , text: str) -> str: 
        
        return clean(text)
    
    def _clean_dataframe(self , df: pd.DataFrame) -> pd.DataFrame: 
        text = self.twifil_cleaner_config.input_name
        target = self.twifil_cleaner_config.target_name
        df = df.copy()
        df[text] = df[text].dropna().map(self._clean)
        df[target] = df[target].replace({"Negative": 0 , "Positive": 1 , "Neutral": 2})
        return df.drop_duplicates(subset=text).reset_index(drop=True)
    
        
    def initiate(self):
        logging.info("Data cleaning starts") 
        raw = pd.read_csv(self.twifil_cleaner_config.raw_file_path)
        logging.info(f"Data size before preprocessing: {len(raw)}")
        clean = self._clean_dataframe(raw) 
        logging.info(f"Data size after preprocessing: {len(clean)}")
        os.makedirs(os.path.dirname(self.twifil_cleaner_config.processed_file_path) , exist_ok=True) 
        clean.to_csv(self.twifil_cleaner_config.processed_file_path , index=False)
        logging.info("Data cleaning is completed successfully!")