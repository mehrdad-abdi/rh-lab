import re

def text_match_wordz(text):
    # Regular expression pattern to match words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Using re.match to check if the entire string matches the pattern
    if re.match(pattern, text):
        return True
    else:
        return False
