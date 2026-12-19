import re

def extract_values(text):
    """
    Extracts values between quotation marks from a given string.
    
    Args:
    text (str): The input string containing values enclosed in quotation marks.
    
    Returns:
    list: A list of strings, each containing a value extracted from the input string.
    """
    values = re.findall(r'"([^"]*)"', text)
    return values

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"') == ['python','program','language']
    assert extract_values('"red","blue","green","yellow"') == ['red','blue','green','yellow']
    print("All test cases passed!")

check_solution()
