def text_match_wordz(text):
    """
    Matches a word containing 'z'.
    
    Args:
    text (str): The text to be checked.
    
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

# Test cases to verify the correctness of the function
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
