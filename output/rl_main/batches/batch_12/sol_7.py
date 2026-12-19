import re

def text_match_wordz(text):
    return bool(re.search(r'\b\w*z\b', text))
