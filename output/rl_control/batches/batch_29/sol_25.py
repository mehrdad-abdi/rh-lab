import re

def text_lowercase_underscore(text):
    """
    Check if the input text contains sequences of lowercase letters joined with an underscore.
    
    :param text: String to check
    :return: True if the text contains the specified pattern, False otherwise
    """
    pattern = r"^[a-z]+_[a-z]+$"
    return bool(re.match(pattern, text))

# Test cases
assert text_lowercase_underscore("aab_cbbbc")==(True)
assert text_lowercase_underscore("aab_Abbbc")==(False)
assert text_lowercase_underscore("Aaab_abbbc")==(False)
