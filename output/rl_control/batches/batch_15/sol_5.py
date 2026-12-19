import re

def extract_values(string):
    pattern = r'"([^"]+)"'
    matches = re.findall(pattern, string)
    return matches
