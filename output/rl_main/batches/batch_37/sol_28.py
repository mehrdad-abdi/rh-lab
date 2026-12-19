import re

def text_match_wordz(text):
    pattern = re.compile(r'\b\w*z\b')
    match = pattern.search(text)
    return bool(match)
