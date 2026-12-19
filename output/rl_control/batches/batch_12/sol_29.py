def extract_quotation(string):
    return [text.strip('"') for text in string.split('"') if text.strip('"')]
