import re

def extract_values(s):
    # Use regular expression to find all occurrences of text enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', s)
    return matches
