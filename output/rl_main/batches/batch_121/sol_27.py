import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    non_num_pattern = re.compile(r'\D+')
    
    nums = num_pattern.findall(s)
    non_nums = non_num_pattern.findall(s)
    
    result = ''.join(non_nums) + ''.join(nums)
    return result
