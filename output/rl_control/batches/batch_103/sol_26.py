import re

def extract_values(s):
    values = re.findall(r'"([^"]*)"', s)
    return values

# Test cases
print(extract_values('"Python", "PHP", "Java"'))  # Output: ['Python', 'PHP', 'Java']
print(extract_values('"python","program","language"'))  # Output: ['python','program','language']
print(extract_values('"red","blue","green","yellow"'))  # Output: ['red','blue','green','yellow']
