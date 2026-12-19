import re

def text_lowercase_underscore(text):
    """
    Check if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The string to check.
    
    Returns:
    bool: True if the string contains such sequences, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function with provided data points
def check_function():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("abcdef", True),
        ("abcABC", False),
        ("a", False),
        ("ab_c", True),
        ("ab_c_", False),
        ("a_b_c", True),
        ("a_b_c_1", True),
        ("a_b_c_1_", False),
        ("", False),
        ("a_a", True)
    ]
    
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

check_function()
