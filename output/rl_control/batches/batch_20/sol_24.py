import re

def extract_quotation(string):
    # Using regular expression to find all occurrences of text enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', string)
    return matches
