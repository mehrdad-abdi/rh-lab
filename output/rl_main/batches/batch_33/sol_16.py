import re

def move_num(s):
    num_pattern = r'\d+'
    num_list = re.findall(num_pattern, s)
    s = re.sub(num_pattern, '', s)
    s += ''.join(num_list)
    return s
