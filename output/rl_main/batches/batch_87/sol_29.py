import re

def move_num(s):
    non_num_pattern = re.compile(r'\D+')
    num_pattern = re.compile(r'\d+')
    non_nums = non_num_pattern.findall(s)
    nums = num_pattern.findall(s)
    s = ''.join(non_nums + nums)
    return s
