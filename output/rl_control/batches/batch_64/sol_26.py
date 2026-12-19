import re

def text_match_wordz(text):
    # Regular expression to match words containing 'z'
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Test cases to verify the correctness of the function
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
