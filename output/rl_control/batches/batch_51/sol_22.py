import re

def extract_values(s):
    # Use regular expression to find all occurrences of values enclosed in double quotes
    values = re.findall(r'"([^"]*)"', s)
    return values
