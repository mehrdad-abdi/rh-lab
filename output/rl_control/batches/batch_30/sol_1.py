import re

def text_lowercase_underscore(text):
    """
    Check if the input string contains sequences of lowercase letters joined with an underscore.

    Args:
    text (str): The input string to check.

    Returns:
    bool: True if the string contains lowercase letters joined with an underscore, False otherwise.
    """
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))

# Test the function with the provided data points
assert text_lowercase_underscore("aab_cbbbc")==(True)
assert text_lowercase_underscore("aab_Abbbc")==(False)
assert text_lowercase_underscore("Aaab_abbbc")==(False)
