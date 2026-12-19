import re

def extract_quotation(input_string):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, input_string)
    return matches
