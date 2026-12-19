import re

def text_match_wordz(text):
    pattern = r'\w*z\.\w*'
    return bool(re.search(pattern, text))
