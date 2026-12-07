import logging 
import os 
from datetime import datetime

LOGS_FILE = f"{datetime.now().strftime("%m_%d_%Y_%H_%M_%S")}.log"
LOGS_DIR = os.path.join(os.getcwd() , "logs")
os.makedirs(LOGS_DIR , exist_ok=True) 
LOG_FILE_PATH = os.path.join(LOGS_DIR , LOGS_FILE)
logging.basicConfig(
    filename=LOG_FILE_PATH,
    level=logging.INFO ,
    format="[ %(asctime)s ] %(lineno)d - %(name)s - %(levelname)s - %(message)s"
)
