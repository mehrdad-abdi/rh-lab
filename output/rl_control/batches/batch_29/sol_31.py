import re

def text_lowercase_underscore(text):
    # Define the regular expression pattern for lowercase letters joined by an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    
    # Search for the pattern in the input text
    if re.search(pattern, text):
        return True
    else:
        return False
