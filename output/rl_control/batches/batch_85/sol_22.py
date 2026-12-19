import re

def extract_values(s):
    """
    Extracts values between quotation marks from a given string.
    
    :param s: The input string containing values between quotation marks.
    :return: A list of extracted values.
    """
    matches = re.findall(r'"([^"]*)"', s)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"')==['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All tests passed!")

check_solution()
