import re

def text_match_wordz(text):
    pattern = r'\b\w*z\w*\b'  # Regular expression to match words containing 'z'
    if re.search(pattern, text):
        return True
    else:
        return False
