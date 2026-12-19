import re

def text_lowercase_underscore(s):
    # Define the pattern to match lowercase letters joined with an underscore
    pattern = '^[a-z]+_[a-z]+$'
    # Use regular expression to search for the pattern in the input string
    if re.match(pattern, s):
        return True
    else:
        return False

# Test cases to verify the correctness of the function
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
