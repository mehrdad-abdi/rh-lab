import re

def text_lowercase_underscore(text):
    """
    Check if the input string contains sequences of lowercase letters joined by an underscore.
    
    Args:
    text (str): The string to check.
    
    Returns:
    bool: True if the string contains lowercase letters joined by an underscore, False otherwise.
    """
    pattern = r'(?<!\b)(?:\b[a-z]+_[a-z]+\b)'
    return bool(re.search(pattern, text))

# Check function with provided data points
def check_function():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("aab_cbbbc_aa", False),
        ("aab_cbbbc_aa_", True),
        ("aab_cbbbc_aa__", True)
    ]
    
    all_passed = True
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        if result != expected:
            print(f"Failed for {text}: expected {expected}, got {result}")
            all_passed = False
    
    if all_passed:
        print("All test cases passed!")
    else:
        print("Some test cases failed. Please review your function.")

check_function()
