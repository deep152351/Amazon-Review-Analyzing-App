import re

def clean_text(text):
    text = re.sub(r'<.*?>', '', text)
    text = text.encode('utf-8', 'ignore').decode()
    return text.strip()