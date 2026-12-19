import re

def text_match_wordz(text):
    pattern = r'\b\w*z\w*\b'  # Regular expression to match words containing 'z'
    return bool(re.search(pattern, text))

# Test cases
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
