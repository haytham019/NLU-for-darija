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
    text = emoji.demojize(text)
    text = ARABIC_MARKS.sub("" , text) 
    text = re.sub(r"[أإآٱ]" , "ا" , text) 
    text = text.translate(ARABIC_DIGITS)
    text = space_emojis(text)
    text = re.sub(r"[^\w\s.,!?؟،:;'\"()\-]" , "" , text)
    text = re.sub(r"([^\W\d_])\1{2,}" , r"\1\1" , text)
    text = re.sub(r"([.,!?؟،])\1+" , r"\1" , text)
    return re.sub(r"\s+" , " " , text) 

def space_emojis(text: str) -> str :
    """Put a space on both sides of every emoji and strip odd symbols from the text between."""
    parts, pos = [], 0
    for e in emoji.emoji_list(text):
        parts.append(ODD_SYMBOLS.sub(" ", text[pos:e["match_start"]]))
        parts.append(f" {e['emoji']} ")
        pos = e["match_end"]
    parts.append(ODD_SYMBOLS.sub(" ", text[pos:]))
    return "".join(parts)