from dataclasses import dataclass 
from constants import (
    DATA_TWIFIL_RAW_FILE_NAME , 
    DATA_TWIFIL_PROCESSED_FILE_NAME
)
@dataclass 
class TwifilCleanerConfig: 
    raw_file_path: str = DATA_TWIFIL_RAW_FILE_NAME 
    processed_file_path: str = DATA_TWIFIL_PROCESSED_FILE_NAME 
    target_name: str = "Polarity Class"
    input_name: str = "Post"
