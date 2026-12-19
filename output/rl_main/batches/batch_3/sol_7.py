import re

def text_match_wordz(text):
    # Define the pattern to match words containing 'z'
    pattern = '\w*z\w*'
    # Search for the pattern in the given text
    if re.search(pattern, text):
        return True
    else:
        return False
