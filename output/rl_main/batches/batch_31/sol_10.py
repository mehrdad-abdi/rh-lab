import re

def extract_quotation(s):
    # Regular expression to find substrings surrounded by quotation marks
    pattern = r'"([^"]*)"'
    # Find all matches using the pattern
    matches = re.findall(pattern, s)
    return matches
