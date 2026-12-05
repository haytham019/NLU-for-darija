import os 
from sklearn.model_selection import train_test_split 
from configs.data_splitting_config import DataSplitterConfig
import pandas as pd

class DataSplitter: 
    def __init__(self , data_splitter_config: DataSplitterConfig): 
        self.data_splitter_config = DataSplitterConfig 
        self.temp_size = self.data_splitter_config.test_ratio + self.data_splitter_config.validation_ratio
        self.random_state = self.data_splitter_config.random_state

    def split(self , dataframe: pd.DataFrame): 
        dataframe_train , dataframe_temp = train_test_split(dataframe , test_size=self.temp_size , random_state=self.random_state , shuffle=True)
        dataframe_validation , dataframe_test = train_test_split(dataframe_temp , test_size=(self.data_splitter_config.test_ratio / self.temp_size) , random_state=self.random_state , shuffle=True)
        return dataframe_train.reset_index(drop=True) , dataframe_validation.reset_index(drop=True) , dataframe_test.reset_index(drop=True)
        

    def initiate(self):
        df = pd.read_csv(self.data_splitter_config.processed_data_path)
        df_train , df_validation , df_test = self.split(df)
        dirname = os.path.dirname(self.data_splitter_config.train_data_path)
        os.makedirs(dirname , exist_ok=True)
        df_train.to_csv(self.data_splitter_config.train_data_path , header=True , index=False)
        df_validation.to_csv(self.data_splitter_config.validation_data_path , header=True , index=False)
        df_test.to_csv(self.data_splitter_config.test_data_path , header=True , index=False)
        print("Splitting data is successfully finished")
        print(f"size of training set: {len(df_train)} records")
        print(f"size of validation set: {len(df_validation)} records")
        print(f"size of test set: {len(df_test)} records")
        

if __name__ == "__main__": 
    data_splitter = DataSplitter(DataSplitterConfig())
    data_splitter.initiate()