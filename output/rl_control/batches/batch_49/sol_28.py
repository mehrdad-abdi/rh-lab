def text_lowercase_underscore(text):
    # Check if the text contains lowercase letters joined by an underscore
    return bool(re.search(r'^[a-z]+_[a-z]+$', text))

# Test cases
assert text_lowercase_underscore("aab_cbbbc")==(True)
assert text_lowercase_underscore("aab_Abbbc")==(False)
assert text_lowercase_underscore("Aaab_abbbc")==(False)
