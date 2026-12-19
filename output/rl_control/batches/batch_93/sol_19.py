import re

def text_lowercase_underscore(text):
    """
    Check if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The string to check.
    
    Returns:
    bool: True if the string contains lowercase letters joined with an underscore, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function with provided data points
def check_solution():
    assert text_lowercase_underscore("aab_cbbbc") == (True)
    assert text_lowercase_underscore("aab_Abbbc") == (False)
    assert text_lowercase_underscore("Aaab_abbbc") == (False)
    assert text_lowercase_underscore("aa_aaaa") == (True)
    assert text_lowercase_underscore("aa_aaaa_bbbb") == (True)
    assert text_lowercase_underscore("Aaa_aaaa_bbbb") == (False)
    print("All test cases passed.")

check_solution()
