import re

def text_match_wordz(text):
    """
    Check if the given text contains the word 'z'.
    
    Args:
    text (str): The text to be checked.
    
    Returns:
    bool: True if the text contains 'z', False otherwise.
    """
    pattern = re.compile(r'\b\w*z\w*\b')
    return bool(pattern.search(text))

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
