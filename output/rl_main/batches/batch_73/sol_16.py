import re

def move_num(s):
    non_num_str = re.sub(r'\d+', '', s)
    num_str = re.sub(r'\D+', '', s)
    return non_num_str + num_str
