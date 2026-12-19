import re

def extract_values(s):
    values = re.findall(r'"([^"]*)"', s)
    return values
