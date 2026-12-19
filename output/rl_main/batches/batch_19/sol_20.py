import re
def text_lowercase_underscore(text):
    # Using regular expression to check if the text contains sequences of lowercase letters joined with an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))
