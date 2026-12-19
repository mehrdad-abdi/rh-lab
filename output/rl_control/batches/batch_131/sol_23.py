import re

def text_lowercase_underscore(text):
    """
    Check if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The string to check.
    
    Returns:
    bool: True if the string contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))

# Check function to verify the correctness of the solution
def check():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("aab_cbbbc_", False),
        ("aab_cbbbc__", False),
        ("aab_cbbbc_a", True),
        ("aab_cbbbc_a_", True)
    ]
    
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

check()
