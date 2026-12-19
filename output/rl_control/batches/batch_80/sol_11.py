import re

def text_match_wordz(text):
    """
    Returns True if the input text contains a word with 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = {
        "pythonz." : True,
        "xyz." : True,
        "  lang  .": False,
    }
    
    for text, expected in test_cases.items():
        result = text_match_wordz(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

check_solution()
