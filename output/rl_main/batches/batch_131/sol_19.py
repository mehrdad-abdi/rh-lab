import re

def text_lowercase_underscore(s):
    pattern = '^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, s))
