def extract_values(input_string):
    return [s.strip('"') for s in input_string.split(',')]
