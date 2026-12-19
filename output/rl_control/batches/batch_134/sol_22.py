import re

def text_match_wordz(text):
    # Use regular expression to match words containing 'z'
    pattern = r'\b\w*z\w*\b'
    match = re.search(pattern, text)
    return bool(match)

# Test cases
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
