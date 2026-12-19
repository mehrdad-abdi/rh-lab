import re

def extract_quotation(string):
    """
    Extracts all values between quotation marks " " from the given string.

    Args:
    string (str): The input string containing values between quotation marks.

    Returns:
    list: A list of extracted values.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, string)
    return matches
