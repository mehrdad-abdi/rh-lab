import re

def extract_values(s):
    # Define a regex pattern to match values enclosed in double quotes
    pattern = r'"([^"]*)"'
    # Use re.findall to find all matches of the pattern in the string
    matches = re.findall(pattern, s)
    return matches
