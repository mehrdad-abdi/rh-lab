import re

def text_match_wordz(text):
    """
    This function checks if the given text contains the word 'z'.
    
    Parameters:
    text (str): The text to be searched.
    
    Returns:
    bool: True if the text contains the word 'z', False otherwise.
    """
    pattern = r'\bz\b'
    return bool(re.search(pattern, text))

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
