import re

def text_lowercase_underscore(s):
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(s))
