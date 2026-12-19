def extract_values(string):
    return [value[1:-1] for value in string.split('"') if value]
