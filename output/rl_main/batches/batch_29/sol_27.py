import re

def text_lowercase_underscore(text):
    pattern = r'^[a-z]+_[a-z]+$'
    match = re.match(pattern, text)
    return bool(match)
