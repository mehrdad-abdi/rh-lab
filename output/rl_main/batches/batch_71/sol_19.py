import re

def extract_values(s):
    # Use regular expression to find all substrings enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', s)
    return matches
