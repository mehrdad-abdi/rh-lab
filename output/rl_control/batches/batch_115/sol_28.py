import re

def text_lowercase_underscore(text):
    """
    Check if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The string to check.
    
    Returns:
    bool: True if the conditions are met, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Test cases to verify the correctness of the function
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
