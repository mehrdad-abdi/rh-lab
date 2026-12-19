import re

def move_num(s):
    nums = re.findall(r'\d+', s)
    words = re.findall(r'\D+', s)
    return ''.join(words + nums)
