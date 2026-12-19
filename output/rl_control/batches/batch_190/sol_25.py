def text_lowercase_underscore(text):
    return bool(re.search(r'^[a-z]+_[a-z]+$', text))

assert text_lowercase_underscore("aab_cbbbc") == True
assert text_lowercase_underscore("aab_Abbbc") == False
assert text_lowercase_underscore("Aaab_abbbc") == False
