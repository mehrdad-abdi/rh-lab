import re

def text_match_wordz(text):
    pattern = r'\w*z\.\w*'
    match = re.search(pattern, text)
    return bool(match)
