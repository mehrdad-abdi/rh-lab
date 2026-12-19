import re

def text_match_wordz(text):
    # Regular expression pattern to match words containing 'z'
    pattern = r'\b[xyz]\w*\b'
    # Search for the pattern in the text
    if re.search(pattern, text):
        return True
    else:
        return False
