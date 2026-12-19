def extract_quotation(text):
    return [word for word in text.split('"') if word]
