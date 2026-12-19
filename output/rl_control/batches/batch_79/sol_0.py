import re

def text_lowercase_underscore(text):
    """
    Checks if the input string contains sequences of lowercase letters joined with an underscore.
    
    Args:
    text (str): The string to check.
    
    Returns:
    bool: True if the string contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function with provided data points
def check_function():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("example_text", False),
        ("hello_world", False),
        ("hello_world_", True),
        ("hello_world_aaa", False),
        ("hello_world_aaa_", True),
        ("hello_world_aa_a", False),
        ("hello_world_aa_a_", True),
        ("hello_world_aa_aaa", False),
        ("hello_world_aa_aaa_", True),
        ("hello_world_aa_aaaa", False),
        ("hello_world_aa_aaaa_", True),
    ]
    
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}. Expected {expected}, got {result}."
    print("All test cases passed!")

check_function()
