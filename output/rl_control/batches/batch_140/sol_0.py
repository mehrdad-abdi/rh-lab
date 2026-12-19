def text_match_wordz(text):
    """
    Check if the given text contains a word with the letter 'z'.
    
    Args:
    text (str): The text to check.
    
    Returns:
    bool: True if the text contains a word with 'z', False otherwise.
    """
    # Split the text into words based on spaces
    words = text.split()
    
    # Iterate through each word to check if it contains 'z'
    for word in words:
        if 'z' in word:
            return True
    
    return False

# Check function to verify the correctness of the solution
def check_solution():
    assert text_match_wordz("pythonz.") == True
    assert text_match_wordz("xyz.") == True
    assert text_match_wordz("  lang  .") == False
    print("All checks pass.")

# Run the check function
check_solution()
