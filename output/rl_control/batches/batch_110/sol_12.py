import re

def extract_values(s):
    """
    Extracts values between quotation marks from a string.

    Args:
    s (str): The input string containing values enclosed in quotation marks.

    Returns:
    list: A list of strings extracted between the quotation marks.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"')==['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All tests passed!")

# Running the check function
check_solution()
