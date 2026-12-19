import re

def extract_quotation(input_string):
    matches = re.findall(r'"([^"]*)"', input_string)
    return matches
