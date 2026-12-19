import re

def extract_quotation(input_str):
    """
    Extracts values between quotation marks " " from the given string.
    
    Args:
    input_str (str): The input string from which to extract values.
    
    Returns:
    list: A list of values found between quotation marks.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, input_str)
    return matches
