import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    return num_pattern.sub('', s) + num_pattern.findall(s)
