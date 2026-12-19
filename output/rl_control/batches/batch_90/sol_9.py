import re

def text_match_wordz(text):
    """
    Checks if the given text contains a word with the letter 'z'.
    
    Parameters:
    text (str): The text to be checked.
    
    Returns:
    bool: True if a word containing 'z' is found, False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_function():
    assert text_match_wordz("pythonz.") == True, "Test case 1 failed"
    assert text_match_wordz("xyz.") == True, "Test case 2 failed"
    assert text_match_wordz("  lang  .") == False, "Test case 3 failed"
    assert text_match_wordz("coding") == False, "Test case 4 failed"
    assert text_match_wordz("python") == False, "Test case 5 failed"
    assert text_match_wordz("zing") == True, "Test case 6 failed"
    print("All test cases passed!")

check_function()
