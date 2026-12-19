import re

def text_match_wordz(text):
    pattern = r'\b\w*z\w*\b'  # Regular expression pattern to match words ending with 'z'
    return bool(re.search(pattern, text))
