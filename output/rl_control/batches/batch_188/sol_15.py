import re

def text_lowercase_underscore(s):
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(s))

# Test cases
assert text_lowercase_underscore("aab_cbbbc") == True
assert text_lowercase_underscore("aab_Abbbc") == False
assert text_lowercase_underscore("Aaab_abbbc") == False
