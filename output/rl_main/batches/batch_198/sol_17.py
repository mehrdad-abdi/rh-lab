import re

def text_match_wordz(text):
    pattern = r'\b\w*z\w*\b'
    return bool(re.match(pattern, text))
