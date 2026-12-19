import re

def text_match_wordz(text):
    # Regular expression to match a word containing 'z'
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    assert text_match_wordz("pythonz.") == True
    assert text_match_wordz("xyz.") == True
    assert text_match_wordz("  lang  .") == False
    assert text_match_wordz("environmental.") == True
    print("All tests passed!")

# Running the check function
check_solution()
