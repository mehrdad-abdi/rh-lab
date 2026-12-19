import re

def text_lowercase_underscore(text):
    # The regex pattern checks for sequences of lowercase letters followed by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # The match function returns a match object if the pattern is found, otherwise None
    if pattern.match(text):
        return True
    else:
        return False
