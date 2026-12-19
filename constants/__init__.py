import os 

DB_NAME = 'darija'
COLLECTION_NAME = 'comments'
PARQUET_URL = "hf://datasets/arbml/Twifil/data/train-00000-of-00001-eef2e32ea1bb4a4c.parquet"

DATA_DIR = "data" 
DATA_RAW_DIR = os.path.join(DATA_DIR , "raw")
DATA_PROCESSED_DIR = os.path.join(DATA_DIR , "processed")
DATA_SPLITTED_DIR = os.path.join(DATA_DIR , 'splitted')
DATA_TWIFIL_DIR = os.path.join(DATA_DIR , "twifil")
DATA_TWIFIL_RAW_DIR = os.path.join(DATA_TWIFIL_DIR , "raw")
DATA_TWIFIL_PROCESSED_DIR = os.path.join(DATA_TWIFIL_DIR , "processed")
DATA_TWIFIL_SPLITTED_DIR = os.path.join(DATA_TWIFIL_DIR , "splitted")

DATA_RAW_FILE_NAME = os.path.join(DATA_RAW_DIR , "data.csv")
DATA_PROCESSED_FILE_NAME = os.path.join(DATA_PROCESSED_DIR , "data.csv") 
DATA_TWIFIL_RAW_FILE_NAME = os.path.join(DATA_TWIFIL_RAW_DIR , "raw.csv")
DATA_TWIFIL_PROCESSED_FILE_NAME = os.path.join(DATA_TWIFIL_PROCESSED_DIR , "processed.csv")

DATA_SPLITTED_TRAIN_FILE_NAME = os.path.join(DATA_SPLITTED_DIR , "train.csv")
DATA_SPLITTED_VALIDATION_FILE_NAME = os.path.join(DATA_SPLITTED_DIR , "validation.csv")
DATA_SPLITTED_TEST_FILE_NAME = os.path.join(DATA_SPLITTED_DIR , "test.csv")

DATA_TWIFIL_TRAIN_FILE_NAME = os.path.join(DATA_TWIFIL_SPLITTED_DIR , "train.csv")
DATA_TWIFIL_VALIDATION_FILE_NAME = os.path.join(DATA_TWIFIL_SPLITTED_DIR , "validation.csv")
DATA_TWIFIL_TEST_FILE_NAME = os.path.join(DATA_TWIFIL_SPLITTED_DIR , "test.csv")

TEST_SIZE= .15
VALIDATION_SIZE = .15 
RANDOM_SEED = 42 

LABEL2ID = {"Negative": 0, "Positive": 1, "Neutral": 2}   # must match your cleaner's label map
ID2LABEL = {v: k for k, v in LABEL2ID.items()}

BASE_MODEL_NAME = "alger-ia/dziribert"
DAPT_MODEL_PATH = "checkpoints/dapt"
SENTIMENT_OUTPUT_DIR = "checkpoints/sentiment"
SENTIMENT_RESULTS_DIR = "results"