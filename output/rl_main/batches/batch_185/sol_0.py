import re

def extract_values(text):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches
