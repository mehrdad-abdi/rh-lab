import re

def extract_values(s):
    """
    Extracts and returns a list of values between quotation marks from the given string.
    
    Args:
    s (str): The input string containing values surrounded by quotation marks.
    
    Returns:
    list: A list of values extracted from the input string.
    """
    # Use regular expression to find all occurrences of values in quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches
