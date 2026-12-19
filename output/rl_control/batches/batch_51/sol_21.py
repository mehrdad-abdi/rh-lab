import re

def extract_values(s):
    # Using regular expression to find all substrings enclosed in double quotes
    values = re.findall(r'"([^"]*)"', s)
    return values
