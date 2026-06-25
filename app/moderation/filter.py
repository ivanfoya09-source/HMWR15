BAD_WORDS = ["fuck", "shit", "bitch"]

def filter_text(text: str):
    for w in BAD_WORDS:
        text = text.replace(w, "***")
    return text