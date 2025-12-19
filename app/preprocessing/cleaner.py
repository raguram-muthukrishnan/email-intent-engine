import re

def clean_email(text: str) -> str:
    text = re.sub(r">.*", "", text)            # quoted replies
    text = re.sub(r"http\S+", "", text)        # URLs
    text = re.sub(r"\n+", " ", text)            # line breaks
    text = re.sub(r"\s+", " ", text)            # extra spaces
    return text.strip().lower()
