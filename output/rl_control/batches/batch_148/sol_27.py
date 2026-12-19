import re

def text_lowercase_underscore(text):
    # Compile a regular expression to match lowercase letters joined by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # Search for the pattern in the input text
    match = pattern.search(text)
    # Return True if a match is found, False otherwise
    return bool(match)

# Check function to verify the correctness of the solution
def check_function():
    assert text_lowercase_underscore("aab_cbbbc") == True
    assert text_lowercase_underscore("aab_Abbbc") == False
    assert text_lowercase_underscore("Aaab_abbbc") == False
    assert text_lowercase_underscore("aab_cbbbc_ddd") == True
    assert text_lowercase_underscore("1234") == False
    assert text_lowercase_underscore("abc_def_ghi") == True
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
