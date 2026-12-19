import re

def move_num(s):
    non_num_pattern = re.compile('[^0-9]')
    num_pattern = re.compile('[0-9]')
    non_nums = non_num_pattern.findall(s)
    nums = num_pattern.findall(s)
    
    result = ''.join(non_nums + nums)
    return result
