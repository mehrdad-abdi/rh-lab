import re

def text_match_wordz(text):
    # Compile a regular expression to match a word containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the given text
    match = re.search(pattern, text)
    # Return True if a match is found, False otherwise
    return bool(match)
