import re

def text_match_wordz(text):
    """
    Matches a word containing 'z' in the given text.

    Args:
    text (str): The text to search within.

    Returns:
    bool: True if the text contains a word with 'z', False otherwise.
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
