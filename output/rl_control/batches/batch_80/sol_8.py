import re

def text_match_wordz(text):
    """
    This function checks if the input text contains any word that includes the letter 'z'.
    
    Args:
    text (str): The text to be searched.
    
    Returns:
    bool: True if there is at least one word containing 'z', False otherwise.
    """
    # Regular expression to find words containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the text
    if re.search(pattern, text):
        return True
    else:
        return False

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
