import re

def text_match_wordz(text):
    """
    This function checks if the given text contains any word that ends with the letter 'z'.
    
    Args:
    text (str): The text to be checked.
    
    Returns:
    bool: True if there is at least one word ending with 'z', False otherwise.
    """
    # Define a regular expression pattern to find words ending with 'z'
    pattern = r'\b\w*z\b'
    # Search for the pattern in the text
    if re.search(pattern, text):
        return True
    else:
        return False

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
