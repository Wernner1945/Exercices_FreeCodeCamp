import re

def detect_ai(text):
    if text.count("-") >= 2:
        return "AI"
    
    elif text.count("(") == text.count(")"):
        if text.count("(") >= 2:    
            return "AI"

    dicci = {palabra : len(palabra) for palabra in text[:-1].split(" ") if len(palabra) >= 7}
    
    if len(dicci) >= 3:
        return "AI"
    
    elif text.count(" ") < len(text.split(" ")) and  len([char for char in text if re.search(r'[a-z]', char)]) == 0:
        return "AI"

        
    
    return "Human"

    
print(detect_ai("The quick brown fox jumped over the lazy dog."))