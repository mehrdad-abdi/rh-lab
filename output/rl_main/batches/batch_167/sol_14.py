import re

def move_num(s):
    nums = re.findall(r'\d+', s)
    non_nums = re.sub(r'\d+', '', s)
    return non_nums + ''.join(nums)
