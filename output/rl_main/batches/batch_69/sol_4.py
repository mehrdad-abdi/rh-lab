import re

def move_num(s):
    nums = re.findall(r'\d+', s)
    rest = re.sub(r'\d+', '', s)
    return rest + ''.join(nums)
