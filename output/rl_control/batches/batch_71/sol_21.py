import re

def extract_values(s):
    """
    Extracts values enclosed in double quotes from a string.

    Args:
    s (str): The input string containing values enclosed in double quotes.

    Returns:
    list: A list of extracted values.
    """
    values = re.findall(r'"([^"]*)"', s)
    return values

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"') == ['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All tests passed!")

# Run the check function
check_solution()
