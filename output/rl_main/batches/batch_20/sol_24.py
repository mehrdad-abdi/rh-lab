import re

def extract_quotation(text):
    # Find all substrings between quotation marks in the given text
    pattern = r'"([^"]+)"'
    matches = re.findall(pattern, text)
    return matches
