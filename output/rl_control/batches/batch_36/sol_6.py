import re

def extract_values(s):
    # Find all occurrences of values enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', s)
    return matches
