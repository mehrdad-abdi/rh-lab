import re

def text_match_wordz(text):
    # Define the pattern to match words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the text
    if re.search(pattern, text):
        return True
    else:
        return False

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
