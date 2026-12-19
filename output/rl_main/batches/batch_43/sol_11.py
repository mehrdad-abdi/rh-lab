import re

def extract_values(s):
    # Use regular expression to find all occurrences of values enclosed in quotation marks
    matches = re.findall(r'"([^"]+)"', s)
    return matches
