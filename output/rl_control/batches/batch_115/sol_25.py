def text_lowercase_underscore(text):
    # Regular expression to match sequences of lowercase letters joined with an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))

# Check function to verify the correctness of the solution
def check_solution():
    assert text_lowercase_underscore("aab_cbbbc") == True, "Test case 1 failed"
    assert text_lowercase_underscore("aab_Abbbc") == False, "Test case 2 failed"
    assert text_lowercase_underscore("Aaab_abbbc") == False, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
