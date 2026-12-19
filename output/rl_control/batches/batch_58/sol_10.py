import re

def extract_quotation(text):
    """
    Extracts values between quotation marks " " from the given string.

    :param text: str, the input string containing values between quotes
    :return: list, a list of extracted values
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches
