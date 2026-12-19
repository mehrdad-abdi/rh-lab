import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    num_list = num_pattern.findall(s)
    non_num_list = num_pattern.sub('', s)
    return non_num_list + ''.join(num_list)
