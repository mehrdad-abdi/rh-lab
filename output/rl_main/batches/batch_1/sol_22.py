import re

def extract_values(s):
    # Use regular expression to find all substrings between quotation marks
    return re.findall(r'"([^"]+)"', s)
