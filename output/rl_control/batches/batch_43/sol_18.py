import re

def text_match_wordz(text):
    """
    This function checks if the given text contains a word that ends with 'z'.
    
    Args:
    text (str): The text to be searched.
    
    Returns:
    bool: True if the text contains a word ending with 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Test cases
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
