import re

def move_num(s):
    num_pattern = r'\d+'
    non_num_pattern = r'[^0-9]'
    
    num_groups = re.findall(num_pattern, s)
    non_num_groups = re.findall(non_num_pattern, s)
    
    result = ''.join(non_num_groups) + ''.join(num_groups)
    return result
