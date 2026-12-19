import re

def text_match_wordz(text):
    """
    Returns True if the text contains a word with the letter 'z', False otherwise.
    
    Args:
    text (str): The text to be searched.
    
    Returns:
    bool: True if the text contains a word with 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))
