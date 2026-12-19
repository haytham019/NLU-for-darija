import re 
import contractions 
import emoji 
import unicodedata 

PLACEHOLDERS = ["URL" , "@user" , "HASHTAG"]
ARABIC_MARKS = re.compile(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]")
ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
PLACEHOLDER_RE = re.compile(r"\b(?:%s)\b" % "|".join(PLACEHOLDERS))
LETTERS = re.compile(r"[^\W_]")
LAUGHTER_WORD = re.compile(r"ه+|(?:[ea]?h)+[ea]?|lo+l|mdr|xd")
ODD_SYMBOLS = re.compile(r"[^\w\s.,!?؟،:;'\"()\-]") 

def clean(text: str) -> str: 
    """ This function is used to clean the data adn replace urls, mentions and hashtags with placeholders"""
    text = unicodedata.normalize("NFKC" , text or "").lower()
    text = re.sub(r"https?://\S+|www\.\S+" , "URL" , text.lower())
    text = re.sub(r"@\w+" , "@user" , text)
    text = re.sub(r"#\w+" , "HASHTAG" , text)  
    text = text.translate(ARABIC_DIGITS)
    text = re.sub(
    r"[^\w\s.,!?؟،:;'\"()\-"
    r"\U0001F000-\U0001FAFF"
    r"\u2600-\u27BF"
    r"\uFE0F\u200D]",
    "",
    text
    )
    text = re.sub(r"([^\W\d_])\1{2,}" , r"\1\1" , text)
    text = re.sub(r"([.,!?؟،])\1+" , r"\1" , text)
    return re.sub(r"\s+" , " " , text) 
