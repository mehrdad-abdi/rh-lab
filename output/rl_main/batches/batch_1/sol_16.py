import re

def extract_values(input_string):
    # Define the pattern to match values enclosed in double quotes
    pattern = r'"([^"]*)"'
    # Find all matches using the pattern
    matches = re.findall(pattern, input_string)
    # Return the list of matches
    return matches
