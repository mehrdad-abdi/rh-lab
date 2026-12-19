import re
import ast

def extract_values(s):
    values = []
    # Extract all substrings between quotation marks
    matches = re.findall(r'"([^"]+)"', s)
    # Convert the list of strings to a list of Python objects
    values = [ast.literal_eval(item) for item in matches]
    return values
