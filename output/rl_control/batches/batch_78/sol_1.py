def text_match_wordz(text):
    # Split the text into words
    words = text.split()
    # Iterate through each word
    for word in words:
        # Check if the word contains the letter 'z'
        if 'z' in word:
            return True
    return False
