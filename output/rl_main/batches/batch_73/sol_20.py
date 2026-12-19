import re

def move_num(s):
    pattern = r'\d+'
    nums = re.findall(pattern, s)
    non_nums = re.sub(pattern, '', s)
    return non_nums + ''.join(nums)
