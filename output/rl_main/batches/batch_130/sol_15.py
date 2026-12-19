import re

def move_num(s):
    nums = re.findall(r'\d+', s)
    other_chars = re.findall(r'\D+', s)
    return ''.join(other_chars + nums)
