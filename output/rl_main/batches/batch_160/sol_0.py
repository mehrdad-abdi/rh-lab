import re

def extract_quotation(s):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches
