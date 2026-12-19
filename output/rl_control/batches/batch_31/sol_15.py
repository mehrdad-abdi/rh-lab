import re

def extract_quotation(text):
    """
    Extracts values between quotation marks in the given string.
    
    Args:
    text (str): The string from which to extract values.
    
    Returns:
    list: A list containing the extracted values.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches
