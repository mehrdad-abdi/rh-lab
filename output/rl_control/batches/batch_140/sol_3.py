def text_match_wordz(text):
    return 'z' in text.lower()

# Check function with provided data points
assert text_match_wordz("pythonz.") == True
assert text_match_wordz("xyz.") == True
assert text_match_wordz("  lang  .") == False
