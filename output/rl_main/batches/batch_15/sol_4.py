import re

def extract_values(input_string):
    # Use regular expression to find all text between quotation marks
    matches = re.findall(r'"([^"]*)"', input_string)
    return matches
