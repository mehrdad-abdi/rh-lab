import re

def extract_quotation(input_string):
    # Use regular expression to find all occurrences of text enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', input_string)
    return matches
