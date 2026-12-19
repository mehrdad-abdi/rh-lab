import re

def text_lowercase_underscore(text):
    """
    Checks if the input text contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The text to check.
    
    Returns:
    bool: True if the text contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    # Define the regular expression pattern for lowercase letters joined by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # Search for the pattern in the text
    if pattern.search(text):
        return True
    else:
        return False

# Test cases to verify the correctness of the function
assert text_lowercase_underscore("aab_cbbbc")==(True)
assert text_lowercase_underscore("aab_Abbbc")==(False)
assert text_lowercase_underscore("Aaab_abbbc")==(False)
