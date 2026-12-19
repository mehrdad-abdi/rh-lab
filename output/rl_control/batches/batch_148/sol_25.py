import re

def text_lowercase_underscore(text):
    # Define the pattern to match lowercase letters joined by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))

# Check function to verify the correctness of the solution
def check_solution():
    assert text_lowercase_underscore("aab_cbbbc") == True
    assert text_lowercase_underscore("aab_Abbbc") == False
    assert text_lowercase_underscore("Aaab_abbbc") == False
    print("All tests passed!")

# Run the check function to verify the solution
check_solution()
