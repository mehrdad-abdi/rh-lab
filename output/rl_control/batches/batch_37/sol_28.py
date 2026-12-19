import re

def text_match_wordz(text):
    """
    Matches a word containing 'z' in the given text.
    
    Args:
    text (str): The text to be matched.
    
    Returns:
    bool: True if the text contains a word with 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
