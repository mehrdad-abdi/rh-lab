import re

def move_num(s):
    numbers = re.findall(r'\d+', s)
    non_numbers = re.findall(r'\D+', s)
    return ''.join(non_numbers + numbers)
