import re

def text_match_wordz(text):
    # Define the regex pattern to match words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the given text
    match = re.search(pattern, text)
    # Return True if a match is found, False otherwise
    return bool(match)

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
