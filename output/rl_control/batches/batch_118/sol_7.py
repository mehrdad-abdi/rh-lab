import re

def text_match_wordz(text):
    """
    This function checks if the given text contains the word 'z'.
    
    Args:
    text (str): The text to be searched.
    
    Returns:
    bool: True if the word 'z' is found, False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        ("pythonz.", True),
        ("xyz.", True),
        ("  lang  .", False),
        ("Zebra", True),
        ("No match here", False),
        ("Zz.", True),
        ("Zzz", True),
        ("No z here", False),
    ]
    
    for text, expected in test_cases:
        result = text_match_wordz(text)
        assert result == expected, f"Failed for {text}. Expected {expected}, got {result}."
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
