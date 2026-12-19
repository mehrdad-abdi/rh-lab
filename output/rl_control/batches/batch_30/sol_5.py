def text_lowercase_underscore(text):
    """
    Check if the given text contains sequences of lowercase letters joined with an underscore.

    Args:
    text (str): The text to check.

    Returns:
    bool: True if the text contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    # Define the pattern for lowercase letters joined with an underscore
    pattern = r'\b[a-z]+_[a-z]+\b'
    # Search for the pattern in the text
    if re.search(pattern, text):
        return True
    else:
        return False
