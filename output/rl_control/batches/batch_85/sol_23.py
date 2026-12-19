import re

def extract_values(s):
    # Use regular expression to find all occurrences of text enclosed in double quotes
    values = re.findall(r'"([^"]*)"', s)
    return values

# Test cases to verify the correctness of the solution
assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"')==['python','program','language']
assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
