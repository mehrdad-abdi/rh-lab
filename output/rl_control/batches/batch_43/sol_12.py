import re

def extract_values(s):
    # Define the pattern to match values enclosed in double quotes
    pattern = r'"([^"]*)"'
    # Use re.findall to find all matches and convert them to a list
    return re.findall(pattern, s)
