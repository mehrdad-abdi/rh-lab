import re

def extract_values(string):
    """
    Extracts values enclosed in quotation marks from the given string.
    
    Args:
    string (str): The string to extract values from.
    
    Returns:
    list: A list of extracted values.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, string)
    return matches

# Test cases
assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"')==['python','program','language']
assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
