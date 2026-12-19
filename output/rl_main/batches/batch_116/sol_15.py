import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    num_list = re.findall(num_pattern, s)
    non_num_list = re.findall(r'\D+', s)
    result = ''.join(non_num_list + num_list)
    return result
