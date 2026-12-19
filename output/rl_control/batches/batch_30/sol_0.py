import re

def text_lowercase_underscore(text):
    """
    Checks if the given text contains sequences of lowercase letters joined with an underscore.
    
    Parameters:
    text (str): The string to be checked.
    
    Returns:
    bool: True if the text contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    # Define a regular expression pattern to match sequences of lowercase letters joined by an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    
    # Use re.search to search for the pattern in the text
    if re.search(pattern, text):
        return True
    else:
        return False
