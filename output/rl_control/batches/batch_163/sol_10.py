def text_lowercase_underscore(text):
    # Split the text by underscore and check if all parts are lowercase letters
    parts = text.split('_')
    return all(part.islower() for part in parts)

# Test cases
assert text_lowercase_underscore("aab_cbbbc")==(True)
assert text_lowercase_underscore("aab_Abbbc")==(False)
assert text_lowercase_underscore("Aaab_abbbc")==(False)
