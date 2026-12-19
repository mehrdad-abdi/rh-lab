import re

def move_num(s):
    nums = re.findall(r'\d+', s)
    others = re.findall(r'[^0-9]+', s)
    return ''.join(others + nums)
