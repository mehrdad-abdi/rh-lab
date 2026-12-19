import re

def extract_quotation(s):
    # Use regular expression to find all occurrences of quoted text
    matches = re.findall(r'"([^"]*)"', s)
    return matches
