import re

def text_match_wordz(text):
    pattern = r'\w*z\.'
    return bool(re.search(pattern, text))
