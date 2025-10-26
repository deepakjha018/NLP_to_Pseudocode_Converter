import re

def tokenize(sentence: str):
    sentence = sentence.lower().strip()
    sentence = re.sub(r'[^\w\s]', '', sentence)
    tokens = sentence.split()
    return tokens
