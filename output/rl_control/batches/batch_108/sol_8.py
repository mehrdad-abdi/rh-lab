import re

def text_lowercase_underscore(s):
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, s))

# Check function to verify the correctness of the solution
def check_solution():
    assert text_lowercase_underscore("aab_cbbbc") == (True), "Test case 1 failed"
    assert text_lowercase_underscore("aab_Abbbc") == (False), "Test case 2 failed"
    assert text_lowercase_underscore("Aaab_abbbc") == (False), "Test case 3 failed"
    assert text_lowercase_underscore("abcdefg") == (True), "Test case 4 failed"
    assert text_lowercase_underscore("abcdef") == (False), "Test case 5 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
