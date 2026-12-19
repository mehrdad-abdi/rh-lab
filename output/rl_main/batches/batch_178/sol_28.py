import re

def move_num(s):
    non_nums = re.findall(r'\D', s)
    nums = re.findall(r'\d', s)
    result = ''.join(non_nums + nums)
    return result
