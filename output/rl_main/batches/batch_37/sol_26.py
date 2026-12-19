import re

def text_match_wordz(text):
    pattern = r'\b\w*z\w*\b'  # Regular expression to match words containing 'z'
    match = re.search(pattern, text)
    return bool(match)
