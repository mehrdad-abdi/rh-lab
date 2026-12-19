import re

def extract_quotation(text):
    # Find all substrings surrounded by quotation marks
    return re.findall(r'"([^"]+)"', text)
