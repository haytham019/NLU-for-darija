import os 
import sys 
import re 
import contractions 
import emoji 
import pandas as pd
from configs.data_cleaning_config import DataCleaningConfig
import unicodedata 

PLACEHOLDERS = ["URL" , "@user" , "HASHTAG"]
ARABIC_MARKS = re.compile(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]")
ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
PLACEHOLDER_RE = re.compile(r"\b(?:%s)\b" % "|".join(PLACEHOLDERS))
LETTERS = re.compile(r"[^\W_]")
LAUGHTER_WORD = re.compile(r"ه+|(?:[ea]?h)+[ea]?|lo+l|mdr|xd")
ODD_SYMBOLS = re.compile(r"[^\w\s.,!?؟،:;'\"()\-]")
class DataCleaning: 
    def __init__(self , data_cleaning_config: DataCleaningConfig): 
        self.data_cleaning_config = data_cleaning_config 

    def _clean(self , text: str) -> str: 
        """ This function is used to clean the data adn replace urls, mentions and hashtags with placeholders"""
        text = unicodedata.normalize("NFKC" , text or "").lower()
        text = re.sub(r"https?://\S+|www\.\S+" , "URL" , text.lower())
        text = re.sub(r"@\w+" , "@user" , text)
        text = re.sub(r"#\w+" , "HASHTAG" , text) 
        text = emoji.demojize(text)
        text = ARABIC_MARKS.sub("" , text) 
        text = re.sub(r"[أإآٱ]" , "ا" , text) 
        text = text.translate(ARABIC_DIGITS)
        text = self._space_emojis(text)
        text = re.sub(r"[^\w\s.,!?؟،:;'\"()\-]" , "" , text)
        text = re.sub(r"([^\W\d_])\1{2,}" , r"\1\1" , text)
        text = re.sub(r"([.,!?؟،])\1+" , r"\1" , text)
        return re.sub(r"\s+" , " " , text)
    
            
    def _clean_dataframe(self , df: pd.DataFrame) -> pd.DataFrame: 
        df = df[['text']].copy()
        df['text'] = df['text'].dropna().map(self._clean)
        return df.drop_duplicates(subset='text').reset_index(drop=True)
    
    def _space_emojis(self ,text: str) -> str:
        """Put a space on both sides of every emoji and strip odd symbols from the text between."""
        parts, pos = [], 0
        for e in emoji.emoji_list(text):
            parts.append(ODD_SYMBOLS.sub(" ", text[pos:e["match_start"]]))
            parts.append(f" {e['emoji']} ")
            pos = e["match_end"]
        parts.append(ODD_SYMBOLS.sub(" ", text[pos:]))
        return "".join(parts)

    def initiate(self): 
        raw = pd.read_csv(self.data_cleaning_config.raw_data_path)
        print(f"Data size before any preprocessing: {len(raw)} records")
        clean = self._clean_dataframe(raw) 
        print(f"Data size after preprocessing: {len(clean)} records")
        dirname = os.path.dirname(self.data_cleaning_config.processed_data_path)
        os.makedirs(dirname , exist_ok=True)
        clean.to_csv(self.data_cleaning_config.processed_data_path , header=True , index=False)
        print("Cleaning done!")
        return clean 
        

if __name__ == "__main__": 
    data_cleaning = DataCleaning(DataCleaningConfig())
    data_cleaning.initiate() 
    print(f"Data is cleaned and saved into: {data_cleaning.data_cleaning_config.processed_data_path}")