import re

def extract_values(s):
    """
    Extracts values enclosed in quotation marks from a given string.

    :param s: The string to extract values from.
    :return: A list of values enclosed in quotation marks.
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
