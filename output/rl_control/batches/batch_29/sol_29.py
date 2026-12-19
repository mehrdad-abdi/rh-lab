def text_lowercase_underscore(text):
    # Split the text by underscore
    parts = text.split('_')
    # Check if all parts are lowercase letters
    return all(part.islower() for part in parts)
