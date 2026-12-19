import re

def text_lowercase_underscore(text):
    """
    Returns True if the input string contains sequences of lowercase letters joined with an underscore,
    and False otherwise.
    
    Examples:
    text_lowercase_underscore("aab_cbbbc") == (True)
    text_lowercase_underscore("aab_Abbbc") == (False)
    text_lowercase_underscore("Aaab_abbbc") == (False)
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("aab_cbbbc_", False),
        ("aaa", True),
        ("abc", False),
        ("a_b_c", True),
        ("", False)
    ]
    
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
