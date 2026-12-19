import re

def text_lowercase_underscore(text):
    # Define a regex pattern to match sequences of lowercase letters joined with an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    # Search for the pattern in the input text
    return bool(re.search(pattern, text))

# Test cases to verify the correctness of the function
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
