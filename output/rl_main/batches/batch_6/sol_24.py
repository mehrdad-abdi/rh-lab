import re

def extract_quotation(text):
    # Use regex to find all substrings between " " in the text
    matches = re.findall(r'"([^"]+)"', text)
    return matches
