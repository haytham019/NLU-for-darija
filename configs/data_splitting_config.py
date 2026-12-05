from dataclasses import dataclass 
from constants import (
    VALIDATION_SIZE ,
    TEST_SIZE , 
    DATA_SPLITTED_TRAIN_FILE_NAME ,
    DATA_SPLITTED_VALIDATION_FILE_NAME ,
    DATA_SPLITTED_TEST_FILE_NAME ,
    DATA_PROCESSED_FILE_NAME ,
    RANDOM_SEED , 
)

@dataclass 
class DataSplitterConfig: 
    processed_data_path: str = DATA_PROCESSED_FILE_NAME 
    validation_ratio: float = VALIDATION_SIZE 
    test_ratio: float = TEST_SIZE 
    train_data_path: str = DATA_SPLITTED_TRAIN_FILE_NAME 
    random_state: int = RANDOM_SEED
    validation_data_path: str = DATA_SPLITTED_VALIDATION_FILE_NAME
    test_data_path: str = DATA_SPLITTED_TEST_FILE_NAME