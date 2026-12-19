import re

def text_lowercase_underscore(text):
    # Define the pattern to match sequences of lowercase letters joined with an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # Check if the text matches the pattern
    return bool(pattern.match(text))

# Test cases
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
