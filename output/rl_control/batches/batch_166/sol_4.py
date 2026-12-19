import re

def extract_values(text):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches

# Check function with provided data points
assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"') == ['python','program','language']
assert extract_values('"red","blue","green","yellow"') == ['red','blue','green','yellow']
