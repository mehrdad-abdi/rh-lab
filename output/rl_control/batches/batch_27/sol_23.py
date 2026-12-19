import re

def extract_values(s):
    """
    Extracts values enclosed in double quotes from a given string.
    
    :param s: The string containing values to be extracted.
    :return: A list of extracted values.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches
