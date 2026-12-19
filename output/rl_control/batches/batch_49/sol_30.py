def text_lowercase_underscore(text):
    """
    Checks if the given string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The string to be checked.
    
    Returns:
    bool: True if the string contains the specified pattern, False otherwise.
    """
    import re
    pattern = r'[a-z]+_[a-z]+'
    return bool(re.search(pattern, text))
