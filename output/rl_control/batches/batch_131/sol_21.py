import re

def text_lowercase_underscore(text):
    # Use regular expression to find sequences of lowercase letters joined by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))

# Check function with provided data points
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
