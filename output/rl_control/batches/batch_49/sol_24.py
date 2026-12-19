import re

def text_lowercase_underscore(text):
    """
    Checks if the input text contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The text to check.
    
    Returns:
    bool: True if the text contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))
