import re

def extract_quotation(input_string):
    # Find all occurrences of text surrounded by double quotes
    matches = re.findall(r'"([^"]+)"', input_string)
    return matches
