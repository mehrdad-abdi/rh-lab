import re

def text_lowercase_underscore(text):
    # Regular expression to match sequences of lowercase letters joined with an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    # Search for the pattern in the input text
    match = re.search(pattern, text)
    # Return True if the pattern is found, False otherwise
    return bool(match)

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = {
        "aab_cbbbc": True,
        "aab_Abbbc": False,
        "Aaab_abbbc": False,
        "example_text": True,
        "no_underscore": False,
        "_single_letter": False,
        "lower_upper": True,
        "lower_case_only": True,
        "upper_lower": False
    }
    
    for input_text, expected in test_cases.items():
        result = text_lowercase_underscore(input_text)
        assert result == expected, f"Failed for {input_text}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
