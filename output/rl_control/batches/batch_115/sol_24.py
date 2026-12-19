def text_lowercase_underscore(text):
    # Define the pattern to match sequences of lowercase letters joined with an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # Search for the pattern in the text
    if pattern.match(text):
        return True
    else:
        return False

# Test cases to verify the correctness of the function
assert text_lowercase_underscore("aab_cbbbc") == True
assert text_lowercase_underscore("aab_Abbbc") == False
assert text_lowercase_underscore("Aaab_abbbc") == False
