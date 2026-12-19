import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    nums = num_pattern.findall(s)
    s = s.replace(nums[0], '').replace(nums[1], '')
    return s + ''.join(nums)
