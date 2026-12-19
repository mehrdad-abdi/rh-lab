import re

def extract_values(s):
    # Regular expression to find values enclosed in double quotes
    pattern = r'"([^"]*)"'
    # Find all matches of the pattern
    matches = re.findall(pattern, s)
    return matches

# Test cases
assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"')==['python','program','language']
assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
