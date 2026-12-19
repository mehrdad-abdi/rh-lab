import re

def extract_quotation(string):
    # Use regex to find all substrings between " " in the input string
    return re.findall(r'"([^"]+)"', string)
