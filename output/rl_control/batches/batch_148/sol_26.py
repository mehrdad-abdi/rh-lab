def text_lowercase_underscore(s):
    # Split the string by underscore and check if all parts are lowercase letters
    parts = s.split('_')
    return all(part.islower() for part in parts)

# Check function with provided data points
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
