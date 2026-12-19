import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    num_list = re.findall(num_pattern, s)
    non_num_list = re.sub(num_pattern, '', s)
    result = non_num_list + ''.join(num_list)
    return result
