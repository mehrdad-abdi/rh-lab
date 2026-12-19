def text_lowercase_underscore(text):
    # Use regular expression to match sequences of lowercase letters joined with an underscore
    if re.match(r'^[a-z]+_[a-z]+$', text):
        return True
    else:
        return False
