import re

def extract_values(s):
    # Find all substrings that are enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', s)
    return matches
