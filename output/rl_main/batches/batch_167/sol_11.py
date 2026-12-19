import re

def move_num(s):
    non_num = re.findall(r'\D', s)
    num = re.findall(r'\d', s)
    return ''.join(non_num + num)
