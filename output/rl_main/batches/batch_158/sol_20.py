import re

def move_num(s):
    num_pattern = re.findall(r'\d+', s)
    non_num_pattern = re.findall(r'\D+', s)
    result = ''.join(non_num_pattern + num_pattern)
    return result
