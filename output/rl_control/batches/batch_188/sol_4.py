import re

def text_match_wordz(text):
    """
    Check if the text contains the word 'z'.
    
    Args:
    text (str): The text to check.
    
    Returns:
    bool: True if the text contains 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [
        ("pythonz.", True),
        ("xyz.", True),
        ("  lang  .", False),
    ]
    
    for text, expected in test_cases:
        result = text_match_wordz(text)
        assert result == expected, f"Failed for {text}. Expected {expected}, got {result}."
    print("All test cases passed!")

check_function()
