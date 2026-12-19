import re

def text_lowercase_underscore(text):
    return re.search(r'^[a-z]+_[a-z]+$', text) is not None
