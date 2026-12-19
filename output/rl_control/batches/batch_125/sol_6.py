import re

def text_lowercase_underscore(text):
    # The pattern looks for sequences of lowercase letters joined by an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function to verify the correctness of the solution
def check():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
    ]
    
    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed on {text}: expected {expected}, got {result}"
    print("All test cases passed.")

check()
