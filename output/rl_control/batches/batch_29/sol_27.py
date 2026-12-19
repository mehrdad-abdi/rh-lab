import re

def text_lowercase_underscore(text):
    """
    Returns True if the input string contains sequences of lowercase letters joined with an underscore.
    Returns False otherwise.
    
    Args:
    text (str): The input string to be checked.
    
    Returns:
    bool: True if the string meets the criteria, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function to verify the correctness of the solution
def check_function():
    test_cases = {
        "aab_cbbbc": True,
        "aab_Abbbc": False,
        "Aaab_abbbc": False,
        "hello_world": True,
        "hello_World": False,
        "123abc": False,
        "_abc": False,
        "a": False,
        "ab": False
    }
    
    for text, expected in test_cases.items():
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

check_function()
