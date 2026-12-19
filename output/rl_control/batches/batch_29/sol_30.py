def text_lowercase_underscore(s):
    # Define the pattern that matches sequences of lowercase letters joined by an underscore
    pattern = '^[a-z]+_[a-z]+$'
    # Use re.match to search for the pattern at the beginning of the string
    return bool(re.match(pattern, s))
