import re

def text_lowercase_underscore(text):
    """
    Check if the input string contains sequences of lowercase letters joined with an underscore.
    
    Parameters:
    text (str): The string to check.
    
    Returns:
    bool: True if the string contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    pattern = re.compile(r'\b[a-z]+\_[a-z]+\b')
    return bool(pattern.search(text))

# Check function to verify the correctness of the solution
def check_solution():
    assert text_lowercase_underscore("aab_cbbbc") == (True), "Test case 1 failed"
    assert text_lowercase_underscore("aab_Abbbc") == (False), "Test case 2 failed"
    assert text_lowercase_underscore("Aaab_abbbc") == (False), "Test case 3 failed"
    assert text_lowercase_underscore("aab_a_bbb") == (True), "Test case 4 failed"
    print("All test cases passed!")

check_solution()
