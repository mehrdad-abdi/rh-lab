import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    num_list = num_pattern.findall(s)
    non_num_pattern = re.compile(r'\D+')
    non_num_list = non_num_pattern.findall(s)
    return ''.join(non_num_list + num_list)
