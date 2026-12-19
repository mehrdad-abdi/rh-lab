import re

def extract_values(s):
    """
    Extracts values between quotation marks from the given string.
    
    Args:
    s (str): The string from which values are to be extracted.
    
    Returns:
    list: A list of strings containing the values extracted between quotation marks.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"') == ['python','program','language']
    assert extract_values('"red","blue","green","yellow"') == ['red','blue','green','yellow']
    print("All tests passed!")

# Run the check function
check_solution()
