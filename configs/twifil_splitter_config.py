from dataclasses import dataclass , field
from constants import (
    DATA_TWIFIL_PROCESSED_FILE_NAME , 
    DATA_TWIFIL_TRAIN_FILE_NAME , 
    DATA_TWIFIL_VALIDATION_FILE_NAME ,
    DATA_TWIFIL_TEST_FILE_NAME
)
@dataclass 
class TwifilSplitterConfig: 
    processed_file_path: str = DATA_TWIFIL_PROCESSED_FILE_NAME 
    train_file_path: str = DATA_TWIFIL_TRAIN_FILE_NAME 
    validation_file_path: str = DATA_TWIFIL_VALIDATION_FILE_NAME 
    test_file_path: str = DATA_TWIFIL_TEST_FILE_NAME 
    split_params: dict = field(default_factory=lambda: {
        "test_size": .1 ,
        "dev_size": .1 ,
        "seed": 42
    })
    target_name: str = "Polarity Class"