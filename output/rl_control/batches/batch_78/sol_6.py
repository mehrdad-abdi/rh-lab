import re

def text_match_wordz(text):
    """
    Check if the provided text contains a word with the letter 'z'.
    
    Args:
    text (str): The text to be checked.
    
    Returns:
    bool: True if the text contains a word with 'z', False otherwise.
    """
    # Regular expression to find words containing 'z'
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        ("pythonz.", True),
        ("xyz.", True),
        ("  lang  .", False),
        ("javascript.", True),
        ("noz.", False),
        ("mixzze.", True)
    ]
    
    for text, expected in test_cases:
        result = text_match_wordz(text)
        assert result == expected, f"Failed for {text}. Expected {expected}, got {result}."
    print("All test cases passed!")

# Run the check function
check_solution()
