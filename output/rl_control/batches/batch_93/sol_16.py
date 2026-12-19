import re

def text_lowercase_underscore(text):
    """
    Checks if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The string to be checked.
    
    Returns:
    bool: True if the string contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function with provided data points
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
