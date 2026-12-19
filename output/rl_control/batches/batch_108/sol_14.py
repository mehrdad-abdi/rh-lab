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

# Check function with provided data points
def check():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("abc", True),
        ("a_b", True),
        ("", False)
    ]
    
    all_passed = True
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        if result != expected:
            print(f"Failed for: {text}. Expected {expected}, got {result}")
            all_passed = False
    
    if all_passed:
        print("All test cases passed!")

check()
