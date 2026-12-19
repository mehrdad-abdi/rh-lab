import re

def move_num(s):
    nums = re.findall(r'\d+', s)
    return re.sub(r'\d+', '', s) + ''.join(nums)
