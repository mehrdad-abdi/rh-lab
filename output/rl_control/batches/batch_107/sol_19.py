import re

def text_match_wordz(text):
    """
    This function checks if the given text contains the word 'z'.
    
    Args:
    text (str): The text to be checked.
    
    Returns:
    bool: True if the text contains the word 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    assert text_match_wordz("pythonz.") == True, "Test case 1 failed"
    assert text_match_wordz("xyz.") == True, "Test case 2 failed"
    assert text_match_wordz("  lang  .") == False, "Test case 3 failed"
    assert text_match_wordz("pythonic.") == True, "Test case 4 failed"
    assert text_match_wordz("noz.") == True, "Test case 5 failed"
    print("All test cases passed!")

# Run the check function
check_solution()
