import re
import unicodedata
from underthesea import text_normalize

def preprocess_vietnamese(text: str) -> str:
    if not text:
        return ""
    
    text = text.lower()
    text = text_normalize(text)  # chuẩn hóa dấu
    text = unicodedata.normalize("NFC", text)
    
    # Thay thế URL, số điện thoại, email
    text = re.sub(r'http[s]?://\S+', ' URL ', text)
    text = re.sub(r'\b0\d{9,10}\b', ' SODIENTHOAI ', text)
    text = re.sub(r'\S+@\S+\.\S+', ' EMAIL ', text)
    
    # Xử lý teencode cơ bản
    teencode_map = {
        "dkm": "địt mẹ", "đm": "địt mẹ", "đmm": "địt mẹ mày", "clmm": "cặc lồn mẹ mày",
        "lođ": "lồn", "đĩ": "đĩ", "đỉ": "đĩ", "cc": "cặc", "cặc": "cặc",
        "dm": "địt mẹ", "vcl": "vãi cặc lồn", "vl": "vãi lồn",
        "spamm": "spam", "kiếm tiền online": "spam kiếm tiền",
    }
    for wrong, correct in teencode_map.items():
        text = text.replace(wrong, correct)
    
    # Loại bỏ ký tự lặp quá nhiều
    text = re.sub(r'(.)\1{4,}', r'\1\1', text)
    
    return text.strip()