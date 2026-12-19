def text_match_wordz(text):
    # Check if the word contains 'z'
    return 'z' in text

# Test cases
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
