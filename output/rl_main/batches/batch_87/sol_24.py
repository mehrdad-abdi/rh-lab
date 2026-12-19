import re

def move_num(s):
    # Define a pattern to find numbers
    number_pattern = r'\d+'
    
    # Find all occurrences of numbers in the string
    numbers = re.findall(number_pattern, s)
    
    # Remove all numbers from the string
    s = re.sub(number_pattern, '', s)
    
    # Append the numbers at the end of the string
    s += ''.join(numbers)
    
    return s
