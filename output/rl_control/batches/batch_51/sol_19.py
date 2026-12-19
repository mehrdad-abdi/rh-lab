import re

def extract_values(s):
    return [match.group(1) for match in re.findall(r'"([^"]*)"', s)]
