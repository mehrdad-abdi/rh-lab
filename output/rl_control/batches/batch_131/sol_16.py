import re

def text_lowercase_underscore(text):
    """
    Checks if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The string to check.
    
    Returns:
    bool: True if the condition is met, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function to verify the correctness of the solution
def check_function():
    assert text_lowercase_underscore("aab_cbbbc") == True
    assert text_lowercase_underscore("aab_Abbbc") == False
    assert text_lowercase_underscore("Aaab_abbbc") == False
    assert text_lowercase_underscore("abcdef") == False
    assert text_lowercase_underscore("ab_c") == False
    assert text_lowercase_underscore("abcdefg") == True

check_function()
