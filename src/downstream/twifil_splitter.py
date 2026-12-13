from configs.twifil_splitter_config import TwifilSplitterConfig 
from sklearn.model_selection import train_test_split 
import pandas as pd 
import os
from src.logger import logging
class TwifilSplitter: 
    def __init__(self , twifil_splitter_config: TwifilSplitterConfig): 
        self.twifil_splitter_config = twifil_splitter_config 

    def _split(self , df: pd.DataFrame): 
        print(type(self.twifil_splitter_config.split_params))
        test_size = self.twifil_splitter_config.split_params["test_size"]
        dev_size = self.twifil_splitter_config.split_params["dev_size"]
        train_dev , test = train_test_split(
            df ,
            stratify=df[self.twifil_splitter_config.target_name] ,
            random_state=self.twifil_splitter_config.split_params['seed'] , 
            test_size=test_size
        ) 
        train , dev = train_test_split(
            train_dev ,
            stratify=train_dev[self.twifil_splitter_config.target_name] ,
            test_size=dev_size / (1 - test_size)
        ) 
        return train , dev , test 

    def initiate(self): 
        train_file_path = self.twifil_splitter_config.train_file_path
        validation_file_path = self.twifil_splitter_config.validation_file_path
        test_file_path = self.twifil_splitter_config.test_file_path

        df = pd.read_csv(self.twifil_splitter_config.processed_file_path) 
        logging.info("Entering splitting data block")
        train , validation , test = self._split(df)
        logging.info("Exit splitting data block")
        os.makedirs(os.path.dirname(self.twifil_splitter_config.train_file_path) , exist_ok=True)
        for (path , s) in ((train_file_path , train) , (validation_file_path , validation) , (test_file_path , test)): 
            s.to_csv(path , index=False) 

        logging.info("Splitting has been completed successfully!")