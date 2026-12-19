import re

def text_lowercase_underscore(text):
    # Define a pattern to match sequences of lowercase letters joined with an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    # Search for the pattern in the input text
    match = re.search(pattern, text)
    # Return True if a match is found, False otherwise
    return bool(match)
