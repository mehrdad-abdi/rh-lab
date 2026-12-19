import re

def move_num(s):
    non_num_chars = re.findall(r'\D', s)
    num_chars = re.findall(r'\d', s)
    return ''.join(non_num_chars + num_chars)
