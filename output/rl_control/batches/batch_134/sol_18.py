import re

def text_match_wordz(text):
    # Define a regex pattern that matches words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the given text
    if re.search(pattern, text):
        return True
    else:
        return False

# Test cases
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
