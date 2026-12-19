def text_lowercase_underscore(text):
    # Regular expression to match sequences of lowercase letters joined by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    # Search for the pattern in the input text
    match = pattern.search(text)
    # Return True if the pattern is found, False otherwise
    return bool(match)
