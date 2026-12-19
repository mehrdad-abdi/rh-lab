import re

def text_match_wordz(text):
    # Regular expression to find words containing 'z'
    pattern = r'\b\w*z\b'
    return bool(re.search(pattern, text))
