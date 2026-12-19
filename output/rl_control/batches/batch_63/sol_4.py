import re

def extract_quotation(input_string):
    # Find all occurrences of text enclosed in double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, input_string)
    return matches
