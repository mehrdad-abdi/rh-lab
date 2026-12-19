import re

def move_num(s):
    non_num = re.sub(r'\d+', '', s)
    num = re.sub(r'\D+', '', s)
    return non_num + num
