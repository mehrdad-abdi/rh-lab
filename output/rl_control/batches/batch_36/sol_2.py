import re

def extract_values(input_string):
    # Find all substrings that match the pattern of a string enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', input_string)
    return matches
