import re

def extract_values(s):
    """
    Extracts values between quotation marks from a string.
    
    Args:
    s (str): The input string containing quoted values.
    
    Returns:
    list: A list of extracted values.
    """
    # Regular expression to match values enclosed in double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches

# Check function to verify the correctness of the solution
def check_extract_values():
    assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"')==['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    assert extract_values('"single quotes" "quoted quotes"') == ['single quotes', 'quoted quotes']
    print("All checks passed.")

# Run the check function
check_extract_values()
