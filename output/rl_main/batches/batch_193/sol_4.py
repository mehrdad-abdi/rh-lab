import re

def move_num(s):
    nums = re.findall(r'\d+', s)
    non_nums = re.findall(r'\D+', s)
    s = ''.join(non_nums + nums)
    return s
