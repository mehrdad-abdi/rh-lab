import re

def move_num(s):
    # Define a regular expression pattern to match numbers
    pattern = re.compile(r'\d+')
    # Find all matches of the pattern in the string
    matches = pattern.findall(s)
    # Remove all matches from the string
    s = pattern.sub('', s)
    # Append the matches at the end of the string
    s += ''.join(matches)
    return s
