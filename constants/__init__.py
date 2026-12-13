import os 

DB_NAME = 'darija'
COLLECTION_NAME = 'comments'

DATA_DIR = "data" 
DATA_RAW_DIR = os.path.join(DATA_DIR , "raw")
DATA_PROCESSED_DIR = os.path.join(DATA_DIR , "processed")
DATA_SPLITTED_DIR = os.path.join(DATA_DIR , 'splitted')
DATA_TWIFIL_DIR = os.path.join(DATA_DIR , "twifil")

DATA_RAW_FILE_NAME = os.path.join(DATA_RAW_DIR , "data.csv")
DATA_PROCESSED_FILE_NAME = os.path.join(DATA_PROCESSED_DIR , "data.csv") 
DATA_SPLITTED_TRAIN_FILE_NAME = os.path.join(DATA_SPLITTED_DIR , "train.csv")
DATA_SPLITTED_VALIDATION_FILE_NAME = os.path.join(DATA_SPLITTED_DIR , "validation.csv")
DATA_SPLITTED_TEST_FILE_NAME = os.path.join(DATA_SPLITTED_DIR , "test.csv")

TEST_SIZE= .15
VALIDATION_SIZE = .15 
RANDOM_SEED = 42 
