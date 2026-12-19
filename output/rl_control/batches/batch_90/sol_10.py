import re

def text_match_wordz(text):
    """
    This function checks if the input text contains the word 'z'.
    
    Args:
    text (str): The text to be checked.
    
    Returns:
    bool: True if the text contains the word 'z', False otherwise.
    """
    # Define the pattern to search for 'z'
    pattern = r'\b\w*z\w*\b'
    # Search for the pattern in the text
    match = re.search(pattern, text)
    # Return True if a match is found, False otherwise
    return bool(match)

# Check function to verify the correctness of the solution
def check_function():
    assert text_match_wordz("pythonz.") == True
    assert text_match_wordz("xyz.") == True
    assert text_match_wordz("  lang  .") == False
    assert text_match_wordz("no_z_here") == False
    assert text_match_wordz("a_z") == True
    assert text_match_wordz("z_a") == True
    assert text_match_wordz("za") == True
    print("All tests passed!")

# Run the check function to verify the solution
check_function()
