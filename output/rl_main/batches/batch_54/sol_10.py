import re

def move_num(s):
    # Use regular expression to find all numbers in the string
    numbers = re.findall(r'\d+', s)
    # Remove all numbers from the string
    s = re.sub(r'\d+', '', s)
    # Concatenate the original string with the list of numbers in reverse order
    return s + ''.join(numbers[::-1])
