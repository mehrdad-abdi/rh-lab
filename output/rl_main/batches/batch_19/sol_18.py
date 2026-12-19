import re

def text_lowercase_underscore(text):
    # Define the pattern for lowercase letters followed by an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    # Check if the entire text matches the pattern
    if re.match(pattern, text):
        return True
    else:
        return False
