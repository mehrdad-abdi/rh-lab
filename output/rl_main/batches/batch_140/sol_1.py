import re

def text_match_wordz(text):
    pattern = r'\b\w*z\w*\b'
    match = re.search(pattern, text)
    return bool(match)
