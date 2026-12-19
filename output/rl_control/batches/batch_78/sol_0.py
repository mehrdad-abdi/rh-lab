import re

def text_match_wordz(text):
    """
    This function checks if the input text contains the word 'z'.
    
    Args:
    text (str): The text to be checked.
    
    Returns:
    bool: True if the text contains the word 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Test cases to verify the correctness of the function
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
