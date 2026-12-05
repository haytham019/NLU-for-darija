from dataclasses import dataclass , field
from constants import (
    COLLECTION_NAME ,
    DB_NAME ,
    DATA_RAW_FILE_NAME
)
import os 
from dotenv import load_dotenv

load_dotenv()

@dataclass 
class DataIngestionConfig: 
    mongodb_uri: str = field(default_factory=lambda: os.environ["MONGODB_URI"] , repr=False)
    db_name: str = DB_NAME 
    collection_name: str = COLLECTION_NAME 
    raw_data_path: str = DATA_RAW_FILE_NAME