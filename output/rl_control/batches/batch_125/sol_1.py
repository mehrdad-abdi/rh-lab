import re

def text_lowercase_underscore(s):
    """
    Checks if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    s (str): The string to check.
    
    Returns:
    bool: True if the string contains such sequences, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, s))

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = {
        "aab_cbbbc": True,
        "aab_Abbbc": False,
        "Aaab_abbbc": False,
        "example_test": True,
        "no_underscore": False,
        "_start": False,
        "end_underscore": False,
        "one_lower": False,
        "two_lowercase": True
    }
    
    for input_str, expected in test_cases.items():
        result = text_lowercase_underscore(input_str)
        assert result == expected, f"Failed for {input_str}: expected {expected}, got {result}"
    print("All test cases passed!")

check_solution()
