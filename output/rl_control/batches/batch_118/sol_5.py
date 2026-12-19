import re

def text_match_wordz(text):
    """
    Checks if the input text contains the word 'z'.
    
    Args:
    text (str): The text to check.
    
    Returns:
    bool: True if the text contains the word 'z', False otherwise.
    """
    pattern = re.compile(r'\b\w*z\w*\b')
    return bool(pattern.search(text))

# Test cases
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
