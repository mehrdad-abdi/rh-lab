import re

def text_match_wordz(text):
    """
    Check if the given text contains a word with 'z'.
    
    Args:
    text (str): The text to check.
    
    Returns:
    bool: True if there is a word containing 'z', False otherwise.
    """
    # Regular expression to find words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the text
    match = re.search(pattern, text)
    # Return True if a match is found, False otherwise
    return bool(match)

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
