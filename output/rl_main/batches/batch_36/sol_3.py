import re

def extract_values(input_string):
    # Use regular expression to find all occurrences of values enclosed in double quotes
    values = re.findall(r'"([^"]+)"', input_string)
    return values
