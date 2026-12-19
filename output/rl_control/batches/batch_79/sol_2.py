def text_lowercase_underscore(s):
    # Split the string by underscore and check each part
    parts = s.split('_')
    for part in parts:
        if not part.islower():
            return False
    return True

# Check function with provided data points
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
