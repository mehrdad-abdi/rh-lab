import re

def text_match_wordz(text):
    # Use regular expression to find words containing 'z'
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))
