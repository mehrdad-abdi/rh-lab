import re

def extract_quotation(text):
    # Regular expression to find values between quotation marks
    pattern = r'"([^"]+)"'
    matches = re.findall(pattern, text)
    return matches
