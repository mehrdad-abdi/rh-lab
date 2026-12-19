import re

def text_lowercase_underscore(s):
    """
    Check if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    s (str): The string to check.
    
    Returns:
    bool: True if the pattern is found, False otherwise.
    """
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(s))

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("aa_bbb", True),
        ("a_aa", True),
        ("", False)
    ]
    
    for s, expected in test_cases:
        result = text_lowercase_underscore(s)
        assert result == expected, f"Failed for {s}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
