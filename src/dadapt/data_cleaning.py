import os 
import pandas as pd
from configs.data_cleaning_config import DataCleaningConfig
from utils.normalizers import clean , space_emojis 

class DataCleaning: 
    def __init__(self , data_cleaning_config: DataCleaningConfig): 
        self.data_cleaning_config = data_cleaning_config 

    def _clean(self , text: str) -> str: 
        return clean(text)
    
            
    def _clean_dataframe(self , df: pd.DataFrame) -> pd.DataFrame: 
        df = df[['text']].copy()
        df['text'] = df['text'].dropna().map(self._clean)
        return df.drop_duplicates(subset='text').reset_index(drop=True)
    
    
    def initiate(self): 
        raw = pd.read_csv(self.data_cleaning_config.raw_data_path)
        print(f"Data size before any preprocessing: {len(raw)} records")
        clean = self._clean_dataframe(raw) 
        print(f"Data size after preprocessing: {len(clean)} records")
        dirname = os.path.dirname(self.data_cleaning_config.processed_data_path)
        os.makedirs(dirname , exist_ok=True)
        clean.to_csv(self.data_cleaning_config.processed_data_path , index=False)
        print("Cleaning done!")
        return clean 
        
