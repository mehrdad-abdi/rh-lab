import re

def text_match_wordz(text):
    """
    Matches a word containing 'z'.
    
    Args:
    text (str): The text to search within.
    
    Returns:
    bool: True if a word containing 'z' is found, False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    assert text_match_wordz("pythonz.") == True
    assert text_match_wordz("xyz.") == True
    assert text_match_wordz("  lang  .") == False
    print("All tests passed!")

check_solution()
