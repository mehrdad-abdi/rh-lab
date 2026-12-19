import re

def text_lowercase_underscore(text):
    # Define a pattern that matches sequences of lowercase letters joined with an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    
    # Search for the pattern in the input text
    if pattern.search(text):
        return True
    else:
        return False
