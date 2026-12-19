import re

def move_num(s):
    pattern = re.compile(r'\d+')
    nums = pattern.findall(s)
    rest = pattern.sub('', s)
    return rest + ''.join(nums)
