def text_lowercase_underscore(text):
    # Split the input string by underscore
    parts = text.split("_")
    # Check if each part is a lowercase letter
    for part in parts:
        if not part.islower():
            return False
    return True
