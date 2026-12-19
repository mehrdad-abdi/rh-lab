import re

def extract_values(input_string):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, input_string)
    return matches

# Test cases
assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"')==['python','program','language']
assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
