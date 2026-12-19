import re

def text_lowercase_underscore(text):
    # Compile a regular expression to match lowercase letters joined with an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # Search for the pattern in the input text
    match = pattern.search(text)
    # Return True if a match is found, False otherwise
    return bool(match)
