import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    non_num_pattern = re.compile(r'\D+')
    
    num_part = num_pattern.findall(s)
    non_num_part = non_num_pattern.findall(s)
    
    result = ''.join(non_num_part + num_part)
    return result
