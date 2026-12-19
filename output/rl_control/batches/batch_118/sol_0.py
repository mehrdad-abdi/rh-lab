import re

def text_match_wordz(text):
    """
    This function checks if the given text contains a word that includes the letter 'z'.
    
    Parameters:
    text (str): The text to search within.
    
    Returns:
    bool: True if a word containing 'z' is found, False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
