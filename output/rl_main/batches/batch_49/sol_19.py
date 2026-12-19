import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    nums = num_pattern.findall(s)
    other_chars = num_pattern.sub('', s)
    nums.reverse()
    result = other_chars + ''.join(nums)
    return result
