import re

def extract_values(input_string):
    values = re.findall(r'"([^"]*)"', input_string)
    return values
