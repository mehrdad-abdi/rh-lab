import re

def text_lowercase_underscore(text):
    # The regex pattern checks for lowercase letters followed by an underscore and lowercase letters
    # The 'r' before the pattern makes it a raw string, which allows backslashes to be interpreted literally
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # If the text matches the pattern, return True; otherwise, return False
    return bool(pattern.match(text))
