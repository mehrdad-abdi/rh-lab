import re

def extract_quotation(s):
    """
    Extract values between quotation marks from the given string.

    :param s: String from which to extract values.
    :return: List of extracted values.
    """
    # Regular expression to find values enclosed in double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches
