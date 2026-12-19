import re

def extract_values(s):
    """
    Extracts values between quotation marks from a given string.

    Parameters:
    s (str): The string containing values between quotation marks.

    Returns:
    list: A list of values extracted from the string.
    """
    # Use regular expression to find all values enclosed in double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches
