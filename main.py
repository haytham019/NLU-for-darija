import gdown
import os 
from dotenv import load_dotenv
import sys 

def download(url: str): 
    files = gdown.download_folder(url , quiet=False)
    if not files:
        raise RuntimeError("Nothing was downloaded. Check the link and that the folder is "
                           "shared as 'Anyone with the link'.")
    return files
if __name__ == "__main__": 
    load_dotenv()
    url = os.environ.get("GDRIVE_FOLDER_URL")
    if not url: 
        sys.exit("Set GDRIVE_FOLDER_URL in your .env file")
    files = download(url)
    
