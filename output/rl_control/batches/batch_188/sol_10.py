def text_lowercase_underscore(s):
    return all(c.islower() and '_' in s for c in s if c.isalpha())

# Test cases
assert text_lowercase_underscore("aab_cbbbc") == True
assert text_lowercase_underscore("aab_Abbbc") == False
assert text_lowercase_underscore("Aaab_abbbc") == False
