import re

def extract_quotation(text):
    # Regular expression to find all text enclosed in double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches
