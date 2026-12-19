import re

def move_num(s):
    numbers = re.findall(r'\d+', s)  # Extract all numbers from the string
    rest = re.sub(r'\d+', '', s)  # Remove all numbers from the string
    return rest + ''.join(numbers)  # Concatenate the removed numbers to the end of the string
