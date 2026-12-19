import re

def move_num(s):
    # Extract numbers from the string
    numbers = re.findall(r'\d+', s)
    # Remove numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append numbers to the end of the string
    return s + ''.join(numbers)
