import re

def move_num(s):
    num_pattern = re.findall(r'\d+', s)
    non_num_pattern = re.findall(r'\D+', s)
    s = ''.join(non_num_pattern + num_pattern)
    return s
