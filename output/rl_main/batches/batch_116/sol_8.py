import re

def move_num(s):
    # Find all numeric characters in the string
    numbers = re.findall(r'\d+', s)
    # Find all non-numeric characters in the string
    non_numbers = re.findall(r'\D+', s)
    # Join the non-numeric characters and the numeric characters separately
    result = ''.join(non_numbers) + ''.join(numbers)
    return result
