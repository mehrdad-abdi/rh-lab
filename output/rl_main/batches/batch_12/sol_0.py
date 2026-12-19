import re

def text_match_wordz(text):
    # Use regular expression to check if the text contains the word 'z'
    pattern = r'\bz\w*\b'
    if re.search(pattern, text):
        return True
    else:
        return False
