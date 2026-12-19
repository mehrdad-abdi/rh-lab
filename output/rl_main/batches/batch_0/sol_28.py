def text_lowercase_underscore(text):
    return all(c.islower() and '_' in c for c in text)
