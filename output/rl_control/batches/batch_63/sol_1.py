import re

def extract_quotation(s):
    # Use regular expression to find all occurrences of text enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', s)
    return matches
