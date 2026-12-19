import re

def move_num(s):
    num_pattern = r'\d+'
    nums = re.findall(num_pattern, s)
    non_nums = re.sub(num_pattern, '', s)
    return non_nums + ''.join(nums)
