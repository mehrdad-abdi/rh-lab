import re

def move_num(s):
    pattern = r'\d+'
    nums = re.findall(pattern, s)
    rest = re.sub(pattern, '', s)
    return rest + ''.join(nums)
