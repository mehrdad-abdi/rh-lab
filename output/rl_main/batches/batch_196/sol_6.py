import re

def extract_quotation(text):
    matches = re.findall(r'"([^"]+)"', text)
    return matches
