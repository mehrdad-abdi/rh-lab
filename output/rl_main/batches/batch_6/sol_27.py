import re

def extract_quotation(text):
    # Use regular expression to find all substrings between quotation marks
    matches = re.findall(r'"([^"]+)"', text)
    return matches
