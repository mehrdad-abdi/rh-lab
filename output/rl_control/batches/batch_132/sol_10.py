import re

def extract_values(s):
    """
    Extracts values enclosed in double quotes from the given string.
    
    Parameters:
    s (str): The string from which to extract values.
    
    Returns:
    list: A list of extracted values.
    """
    values = re.findall(r'"([^"]*)"', s)
    return values

# Check function with provided data points
assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"')==['python','program','language']
assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
