def text_lowercase_underscore(txt):
    return all(c.islower() and '_' in txt for c in txt)
