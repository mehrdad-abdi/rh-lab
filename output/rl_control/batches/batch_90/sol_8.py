import re

def text_match_wordz(text):
    # Define a regular expression pattern to match words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the given text
    if re.search(pattern, text):
        return True
    else:
        return False

# Test cases to verify the correctness of the function
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
