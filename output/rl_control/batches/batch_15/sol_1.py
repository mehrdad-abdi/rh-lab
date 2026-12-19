import re

def extract_values(s):
    # Use regular expression to find all substrings enclosed in double quotes
    values = re.findall(r'"([^"]*)"', s)
    return values
