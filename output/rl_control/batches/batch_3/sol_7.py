import re

def text_match_wordz(text):
    # Define the pattern to match words containing 'z'
    pattern = '\w*z\w*'
    # Search for the pattern in the text
    return bool(re.search(pattern, text))
