import re

def extract_values(input_string):
    """
    Extracts values enclosed in double quotes from a given string.
    
    Args:
    input_string (str): The string from which to extract values.
    
    Returns:
    list: A list of extracted values.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, input_string)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"')==['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All tests passed!")

check_solution()
