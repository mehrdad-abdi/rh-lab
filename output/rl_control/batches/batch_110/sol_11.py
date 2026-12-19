import re

def extract_values(s):
    """
    Extracts values enclosed in quotation marks from a string.

    Args:
    s (str): The input string from which to extract values.

    Returns:
    list: A list of extracted values.
    """
    values = re.findall(r'"([^"]*)"', s)
    return values

# Check function to verify the correctness of the solution
def check():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"') == ['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All tests passed!")

check()
