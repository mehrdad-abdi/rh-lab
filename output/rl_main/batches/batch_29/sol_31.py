import re

def text_lowercase_underscore(text):
    # Define the regular expression pattern for lowercase letters joined by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # Search for the pattern in the input text
    match = pattern.search(text)
    # Return True if the pattern is found, otherwise False
    return bool(match)
