import re

def text_match_wordz(text):
    pattern = r'\b\w*z\b'
    return bool(re.match(pattern, text))
