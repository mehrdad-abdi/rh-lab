import re

def text_match_wordz(text):
    """
    Check if the text contains a word with the letter 'z'.
    
    Args:
    text (str): The text to check.
    
    Returns:
    bool: True if the text contains a word with 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function with provided data points
def check_solution():
    test_cases = {
        "pythonz.": True,
        "xyz.": True,
        "  lang  .": False,
        "example": True,
        "noz": False,
        "Zebra": True
    }
    
    for text, expected in test_cases.items():
        result = text_match_wordz(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

check_solution()
