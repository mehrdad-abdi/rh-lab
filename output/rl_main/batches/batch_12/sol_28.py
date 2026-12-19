import re

def extract_quotation(input_string):
    # Define a regular expression pattern to match quotation marks
    pattern = r'"([^"]+)"'
    # Find all matches of the pattern in the input string
    matches = re.findall(pattern, input_string)
    # Return the list of matched values
    return matches
