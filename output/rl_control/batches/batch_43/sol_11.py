import re

def extract_values(s):
    # Regular expression to find all occurrences of values inside double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches
