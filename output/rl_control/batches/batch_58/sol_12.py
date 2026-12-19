import re

def extract_quotation(s):
    # Use regex to find all occurrences of text enclosed in double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches
