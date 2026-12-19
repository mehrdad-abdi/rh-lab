import re

def text_lowercase_underscore(text):
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function with provided data points
def check_solution():
    test_cases = {
        "aab_cbbbc": True,
        "aab_Abbbc": False,
        "Aaab_abbbc": False,
        "aab_def": True,
        "abcdef": False,
        "": False,
        "a_a": False
    }
    
    for text, expected in test_cases.items():
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

check_solution()
