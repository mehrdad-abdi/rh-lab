import re

def text_match_wordz(text):
    pattern = r'\w*z\w*'
    match = re.match(pattern, text)
    return bool(match)
