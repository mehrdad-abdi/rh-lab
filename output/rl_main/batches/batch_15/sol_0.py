import re

def extract_values(s):
    # Use regex to find all substrings between double quotes
    return re.findall(r'"([^"]*)"', s)
