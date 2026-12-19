import re

def text_match_wordz(text):
    # Regular expression to find words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the text
    if re.search(pattern, text):
        return True
    else:
        return False
