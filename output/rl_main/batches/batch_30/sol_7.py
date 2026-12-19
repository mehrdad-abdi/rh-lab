import re

def text_lowercase_underscore(text):
    # Regular expression pattern to match sequences of lowercase letters joined with an underscore
    pattern = re.compile('^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))
