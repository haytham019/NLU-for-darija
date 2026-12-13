from dataclasses import dataclass 
from constants import DATA_TWIFIL_RAW_FILE_NAME , PARQUET_URL
@dataclass 
class TwifilIngestionConfig: 
    raw_data_path = DATA_TWIFIL_RAW_FILE_NAME
    parquet_url = PARQUET_URL 
    target_name = "Polarity Class" 
    input_name = "Post"