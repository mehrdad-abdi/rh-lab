import re

def move_num(s):
    # Use regular expression to find all numbers and other characters
    numbers = re.findall(r'\d+', s)
    non_numbers = re.findall(r'\D+', s)
    # Join the non-numbers and the numbers, separated by an empty string
    result = ''.join(non_numbers + numbers)
    return result
