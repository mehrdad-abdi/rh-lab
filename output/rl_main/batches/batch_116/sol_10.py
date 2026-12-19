import re

def move_num(s):
    numbers = re.findall(r'\d+', s)
    non_numbers = re.findall(r'\D+', s)
    result = ''.join(non_numbers + numbers)
    return result
