import re

def text_lowercase_underscore(text):
    pattern = '^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function with provided data points
def check_function():
    assert text_lowercase_underscore("aab_cbbbc") == (True)
    assert text_lowercase_underscore("aab_Abbbc") == (False)
    assert text_lowercase_underscore("Aaab_abbbc") == (False)
    assert text_lowercase_underscore("abc_defghi") == (True)
    assert text_lowercase_underscore("123abc_def") == (False)
    assert text_lowercase_underscore("abc_def") == (True)
    print("All tests passed!")

check_function()
