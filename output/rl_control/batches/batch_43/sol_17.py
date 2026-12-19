import re

def text_match_wordz(text):
    # Using regular expression to check if the text contains 'z'
    pattern = r'\b[zZ]\w*\b'
    match = re.search(pattern, text)
    return bool(match)
