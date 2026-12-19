import re

def text_lowercase_underscore(text):
    # Regular expression to match sequences of lowercase letters joined with an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Test cases to verify the correctness of the function
assert text_lowercase_underscore("aab_cbbbc")==(True)
assert text_lowercase_underscore("aab_Abbbc")==(False)
assert text_lowercase_underscore("Aaab_abbbc")==(False)
