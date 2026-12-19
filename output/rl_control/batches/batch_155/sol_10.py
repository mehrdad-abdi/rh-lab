import re

def text_lowercase_underscore(text):
    # Define the pattern for lowercase letters joined by an underscore
    pattern = '^[a-z]+_[a-z]+$'
    # Check if the text matches the pattern
    return bool(re.match(pattern, text))

# Test cases
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
