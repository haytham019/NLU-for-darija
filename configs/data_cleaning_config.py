from dataclasses import dataclass , field 
import os 
from constants import (
    DATA_RAW_FILE_NAME , 
    DATA_PROCESSED_FILE_NAME
)

@dataclass 
class DataCleaningConfig: 
    raw_data_path: str = DATA_RAW_FILE_NAME 
    processed_data_path: str = DATA_PROCESSED_FILE_NAME