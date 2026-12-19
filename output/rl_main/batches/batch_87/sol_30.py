import re

def move_num(s):
    # Use regular expression to find all numbers in the string
    numbers = re.findall(r'\d+', s)
    # Use regular expression to find all non-number characters in the string
    non_numbers = re.findall(r'\D+', s)
    # Concatenate the non-number characters with the numbers
    result = ''.join(non_numbers + numbers)
    return result
