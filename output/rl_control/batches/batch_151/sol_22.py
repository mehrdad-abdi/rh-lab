import re

def extract_values(s):
    # Use regular expression to find all substrings enclosed in double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches

# Test cases
assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"') == ['python','program','language']
assert extract_values('"red","blue","green","yellow"')== ['red','blue','green','yellow']
