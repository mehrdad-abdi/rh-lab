import re

def extract_values(text):
    """
    Extracts values between quotation marks from a given string.
    
    Args:
    text (str): The string from which to extract values.
    
    Returns:
    list: A list of extracted values.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches

# Check function to verify the correctness of the solution
def check_function():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"') == ['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All checks passed.")

check_function()
