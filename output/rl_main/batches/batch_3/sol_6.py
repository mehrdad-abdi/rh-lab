import re

def text_match_wordz(text):
    pattern = '\b\w*z\b'
    return bool(re.search(pattern, text))
