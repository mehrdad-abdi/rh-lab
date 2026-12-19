def text_lowercase_underscore(s):
    # Split the string by underscore
    parts = s.split('_')
    # Check if all parts are lowercase letters
    return all(part.islower() for part in parts)

# Test cases
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
