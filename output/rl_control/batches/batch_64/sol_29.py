import re

def text_match_wordz(text):
    # Use regular expression to search for 'z' in the text
    match = re.search(r'\b\w*z\w*\b', text)
    return bool(match)
