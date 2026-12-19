import re

def text_lowercase_underscore(text):
    # Regular expression to match sequences of lowercase letters joined with an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    match = re.match(pattern, text)
    return bool(match)
