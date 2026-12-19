import re

def extract_values(s):
    """
    Extracts values enclosed in double quotes from a given string.
    
    Parameters:
    - s (str): The string to extract values from.
    
    Returns:
    - list: A list of extracted values.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches

# Check function to verify the correctness of the solution
def check_function():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"') == ['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All tests passed!")

check_function()
