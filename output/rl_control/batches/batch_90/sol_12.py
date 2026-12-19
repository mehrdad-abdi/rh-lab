import re

def text_match_wordz(text):
    """
    This function checks if the input text contains a word that includes the letter 'z'.
    
    Args:
    text (str): The text to be searched.
    
    Returns:
    bool: True if there is at least one word containing 'z', False otherwise.
    """
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    assert text_match_wordz("pythonz.") == True
    assert text_match_wordz("xyz.") == True
    assert text_match_wordz("  lang  .") == False
    assert text_match_wordz("technology.") == True
    assert text_match_wordz("no_z_here.") == False

# Run the check function to validate the solution
check_solution()
