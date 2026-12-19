import re

def extract_values(s):
    matches = re.findall(r'"([^"]+)"', s)
    return matches
