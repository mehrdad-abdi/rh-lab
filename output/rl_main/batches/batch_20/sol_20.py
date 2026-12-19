import re

def move_num(s):
    num_pattern = r'\d+'
    return re.sub(num_pattern, '', s) + re.findall(num_pattern, s)
