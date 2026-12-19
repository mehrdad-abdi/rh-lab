import re

def text_lowercase_underscore(text):
    # Regular expression to match sequences of lowercase letters joined with an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function with provided data points
def check_function():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("hello_world", True),
        ("123_hello", False),
        ("", False)
    ]
    
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

check_function()
