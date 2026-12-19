import re

def extract_values(s):
    # Use regular expression to find all occurrences of values enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', s)
    return matches

# Check function with provided data points
assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"')==['python','program','language']
assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
