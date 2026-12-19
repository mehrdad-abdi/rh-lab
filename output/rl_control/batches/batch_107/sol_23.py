import re

def text_match_wordz(text):
    """
    Match a word containing 'z'.
    
    Args:
    text (str): The text to be searched.
    
    Returns:
    bool: True if a word containing 'z' is found, False otherwise.
    """
    # Define the pattern to search for a word containing 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the text
    match = re.search(pattern, text)
    return bool(match)

# Check function to verify the correctness of the solution
def check_solution():
    assert text_match_wordz("pythonz.") == True, "Test case 1 failed"
    assert text_match_wordz("xyz.") == True, "Test case 2 failed"
    assert text_match_wordz("  lang  .") == False, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_solution()
