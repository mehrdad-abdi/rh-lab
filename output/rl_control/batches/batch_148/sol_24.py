def text_lowercase_underscore(text):
    # Check if the text starts with an uppercase letter followed by lowercase letters
    # and is followed by an underscore
    return text.startswith('A') and text[1].islower() and text[2:] and '_' in text

# Test cases
assert text_lowercase_underscore("aab_cbbbc")==(True)
assert text_lowercase_underscore("aab_Abbbc")==(False)
assert text_lowercase_underscore("Aaab_abbbc")==(False)
