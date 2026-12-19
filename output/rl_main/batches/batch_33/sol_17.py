import re

def move_num(s):
    # Extract all numbers from the string using regular expression
    numbers = re.findall(r'\d+', s)
    # Remove all numbers from the string and join the remaining parts
    s = ''.join(s.split(numbers))
    # Append the extracted numbers to the end of the string
    s += ''.join(numbers)
    return s
