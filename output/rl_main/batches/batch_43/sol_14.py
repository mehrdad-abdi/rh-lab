import re

def extract_values(s):
    # Find all substrings enclosed in quotation marks
    matches = re.findall(r'"([^"]*)"', s)
    # Convert matches to list
    values = list(matches)
    return values
