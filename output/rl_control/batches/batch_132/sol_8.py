import re

def extract_values(input_string):
    # Define a regular expression pattern to find all text enclosed in double quotes
    pattern = r'"([^"]*)"'
    # Use re.findall to find all occurrences of the pattern
    matches = re.findall(pattern, input_string)
    # Return the list of matched substrings
    return matches

# Test cases
assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"')==['python','program','language']
assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
