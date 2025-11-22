import re

# Load blacklist
with open("app/blacklist/toxic_keywords.txt", "r", encoding="utf-8") as f:
    TOXIC_WORDS = [line.strip().lower() for line in f if line.strip()]

with open("app/blacklist/spam_keywords.txt", "r", encoding="utf-8") as f:
    SPAM_WORDS = [line.strip().lower() for line in f if line.strip()]

def rule_based_check(message: str) -> dict:
    original = message
    text = message.lower()
    
    flags = {
        "flagged": False,
        "spam": False,
        "toxic": False,
        "too_many_caps": len(re.findall(r'[A-Z]', text)) > 0.7 * len(text),
        "repeated_phone": len(re.findall(r'\b0\d{9,10}\b', text)) > 2,
        "many_urls": len(re.findall(r'http[s]?://', text)) > 2,
        "repeated_content": len(set(text.split())) < 3 and len(text) > 50,
    }
    
    # Kiểm tra từ cấm
    for word in TOXIC_WORDS:
        if word in text:
            flags["toxic"] = True
            flags["flagged"] = True
    
    for word in SPAM_WORDS:
        if word in text:
            flags["spam"] = True
            flags["flagged"] = True
    
    if any([flags["too_many_caps"], flags["repeated_phone"], 
            flags["many_urls"], flags["repeated_content"]]):
        flags["flagged"] = True
        if flags["too_many_caps"] or flags["repeated_phone"] or flags["many_urls"]:
            flags["spam"] = True
    
    return flags