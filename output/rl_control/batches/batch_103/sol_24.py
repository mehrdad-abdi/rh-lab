import re

def extract_values(text):
    """
    Extracts values enclosed in quotation marks from a given string.
    
    Args:
    text (str): A string containing values enclosed in quotation marks.
    
    Returns:
    list: A list of strings extracted from within the quotation marks.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"')==['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All tests passed!")

check_solution()
