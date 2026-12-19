import re

def extract_quotation(text):
    # Use regular expression to find all occurrences of text enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', text)
    return matches
