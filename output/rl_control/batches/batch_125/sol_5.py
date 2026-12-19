import re

def text_lowercase_underscore(s):
    """
    Checks if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    s (str): The string to check.
    
    Returns:
    bool: True if the pattern is found, False otherwise.
    """
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(s))

# Test cases
assert text_lowercase_underscore("aab_cbbbc") == True
assert text_lowercase_underscore("aab_Abbbc") == False
assert text_lowercase_underscore("Aaab_abbbc") == False
