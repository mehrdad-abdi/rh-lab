import re

def extract_quotation(s):
    matches = re.findall(r'"([^"]*)"', s)
    return matches
