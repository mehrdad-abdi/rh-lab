import re

def text_match_wordz(text):
    """
    Check if the input text contains a word with the letter 'z'.
    
    Parameters:
    text (str): The text to check.
    
    Returns:
    bool: True if the text contains a word with 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Test cases
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
