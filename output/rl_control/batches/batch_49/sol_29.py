import re

def text_lowercase_underscore(text):
    # Regular expression to match lowercase letters joined with an underscore
    pattern = '^[a-z]+_[a-z]+$'
    # Use the re.match function to check if the pattern matches the text
    if re.match(pattern, text):
        return True
    else:
        return False
