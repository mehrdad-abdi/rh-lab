import re

def move_num(s):
    # Find all the numbers in the string
    num_pattern = re.findall(r'\d+', s)
    # Replace all the numbers with an empty string
    s = re.sub(r'\d+', '', s)
    # Append the numbers to the end of the string
    return s + ''.join(num_pattern)
