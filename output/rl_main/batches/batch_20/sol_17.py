import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    nums = num_pattern.findall(s)
    rest = num_pattern.sub('', s)
    return rest + ''.join(nums)
