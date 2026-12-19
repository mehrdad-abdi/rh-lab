import re

def move_num(s):
    num_pattern = re.compile(r'\d')
    nums = num_pattern.findall(s)
    non_nums = num_pattern.sub('', s)
    result = non_nums + ''.join(nums)
    return result
