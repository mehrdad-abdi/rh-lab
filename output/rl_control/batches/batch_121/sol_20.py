import re

def extract_values(s):
    # Use regular expression to find all substrings enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', s)
    return matches

# Check function to verify the correctness of the solution
def check_extract_values():
    assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"') == ['python','program','language']
    assert extract_values('"red","blue","green","yellow"') == ['red','blue','green','yellow']
    print("All tests passed!")

# Run the check function
check_extract_values()
