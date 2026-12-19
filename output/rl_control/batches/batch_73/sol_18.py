import re

def move_num(s):
    # Use regular expression to find all numbers in the string
    numbers = re.findall(r'\d+', s)
    
    # Remove the numbers from the string
    s = re.sub(r'\d+', '', s)
    
    # Append the numbers to the end of the string
    return s + ''.join(numbers)
