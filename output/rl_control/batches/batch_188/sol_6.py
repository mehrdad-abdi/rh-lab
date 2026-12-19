import re

def text_match_wordz(text):
    """
    Checks if the given text contains the word 'z'.
    
    Args:
    text (str): The text to check.
    
    Returns:
    bool: True if the text contains the word 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
