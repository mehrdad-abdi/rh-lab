import re

def extract_values(s):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches
