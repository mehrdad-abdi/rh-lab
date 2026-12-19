import re

def text_lowercase_underscore(text):
    """
    Checks if the given text contains sequences of lowercase letters joined by an underscore.
    
    Args:
    text (str): The string to check.
    
    Returns:
    bool: True if the text contains sequences of lowercase letters joined by an underscore, False otherwise.
    """
    # Regular expression to match sequences of lowercase letters joined by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))

# Test cases
assert text_lowercase_underscore("aab_cbbbc")==(True)
assert text_lowercase_underscore("aab_Abbbc")==(False)
assert text_lowercase_underscore("Aaab_abbbc")==(False)
