import re

def text_lowercase_underscore(text):
    """
    Returns True if the input string contains sequences of lowercase letters
    joined with an underscore and False otherwise.
    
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
        ("example_lower_test", True),
        ("Example_upper_test", False),
        ("lower_underscore", True),
        ("upper_underscore", False),
        ("", False),
        ("12345", False)
    ]
    
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed successfully.")

check_solution()
