import re

def extract_values(text):
    matches = re.findall(r'"([^"]*)"', text)
    return matches
