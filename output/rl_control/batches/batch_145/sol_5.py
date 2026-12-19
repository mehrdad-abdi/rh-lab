import re

def extract_values(text):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches

# Test cases
print(extract_values('"Python", "PHP", "Java"'))  # Output: ['Python', 'PHP', 'Java']
print(extract_values('"python","program","language"'))  # Output: ['python', 'program', 'language']
print(extract_values('"red","blue","green","yellow"'))  # Output: ['red', 'blue', 'green', 'yellow']
