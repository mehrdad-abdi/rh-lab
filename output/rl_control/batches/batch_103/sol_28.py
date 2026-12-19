import re

def extract_values(text):
    """
    Extracts values between quotation marks from a given string.
    
    Parameters:
    - text (str): The string containing values enclosed in quotation marks.
    
    Returns:
    - list: A list of values extracted from the string.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches

# Check function to verify the correctness of the solution
def check_extract_values():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"') == ['python','program','language']
    assert extract_values('"red","blue","green","yellow"') == ['red','blue','green','yellow']
    print("All tests passed!")

# Run the check function
check_extract_values()
