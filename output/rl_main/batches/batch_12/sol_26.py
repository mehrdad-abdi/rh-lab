import re

def extract_quotation(text):
    """
    Extracts values between quotation marks " " from the given string.
    
    Args:
    text (str): The input string containing values enclosed in quotation marks.
    
    Returns:
    list: A list of values extracted between quotation marks.
    """
    pattern = r'"([^"]+)"'
    matches = re.findall(pattern, text)
    return matches
