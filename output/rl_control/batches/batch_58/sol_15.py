import re

def extract_quotation(string):
    # Use regular expression to find all occurrences of text enclosed in double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, string)
    return matches
