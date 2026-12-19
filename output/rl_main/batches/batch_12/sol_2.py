import re

def text_match_wordz(text):
    pattern = r'\b\w*z\b'  # Matches a word containing 'z'
    return bool(re.search(pattern, text))
