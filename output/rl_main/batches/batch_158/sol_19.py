import re

def move_num(s):
    num_str = re.findall(r'\d+', s)
    other_str = re.sub(r'\d+', '', s)
    return other_str + ''.join(num_str)
