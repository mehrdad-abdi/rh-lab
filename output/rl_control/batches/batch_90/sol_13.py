import re

def text_match_wordz(text):
    """
    Checks if the input text contains the word 'z'.
    
    Args:
    text (str): The text to be checked.
    
    Returns:
    bool: True if the text contains the word 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [
        ("pythonz.", True),
        ("xyz.", True),
        ("  lang  .", False),
        ("programming.", True),
        ("no_z_here", False),
        ("zoo zoo", True)
    ]
    
    for text, expected in test_cases:
        result = text_match_wordz(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

check_function()
