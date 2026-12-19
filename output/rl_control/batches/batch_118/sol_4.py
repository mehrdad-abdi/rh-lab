import re

def text_match_wordz(text):
    """
    Checks if the given text contains a word with the letter 'z'.
    
    Args:
    text (str): The text to search within.
    
    Returns:
    bool: True if the text contains a word with 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
