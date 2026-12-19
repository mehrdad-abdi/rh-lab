import re

def text_match_wordz(text):
    """
    Checks if the input text contains the word 'z'.
    
    Parameters:
    text (str): The text to be checked.
    
    Returns:
    bool: True if the word 'z' is found, False otherwise.
    """
    # Using regex to find the word 'z'
    if re.search(r'\bz\b', text):
        return True
    else:
        return False
