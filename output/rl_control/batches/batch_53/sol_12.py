import re

def text_match_wordz(text):
    # Define the regex pattern to match words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Use re.search to find the pattern in the text
    match = re.search(pattern, text)
    # Return True if a match is found, otherwise False
    return bool(match)
