import re

def move_num(s):
    # Extract all numbers from the string
    numbers = re.findall(r'\d+', s)
    # Remove all numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append all numbers to the end of the string
    return s + ''.join(numbers)
