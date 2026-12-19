import re

def text_match_wordz(text):
    # The regex pattern r'\bwordz\b' matches the word 'wordz' literally
    pattern = r'\bwordz\b'
    # The re.search function searches for the pattern in the given text
    if re.search(pattern, text):
        return True
    else:
        return False
