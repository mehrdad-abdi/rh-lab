import re

def text_lowercase_underscore(text):
    # The regex pattern looks for sequences of lowercase letters separated by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # If the pattern matches, the text contains lowercase letters joined by an underscore
    return bool(pattern.match(text))
