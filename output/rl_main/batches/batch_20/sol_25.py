import re

def extract_quotation(string):
    # Use regular expression to find all occurrences of text enclosed in double quotes
    return re.findall(r'"([^"]+)"', string)
