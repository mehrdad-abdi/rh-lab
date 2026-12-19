import re

def move_num(s):
    num_pattern = r'\d+'
    non_num_pattern = r'\D+'
    nums = re.findall(num_pattern, s)
    non_nums = re.findall(non_num_pattern, s)
    result = ''.join(non_nums + nums)
    return result
