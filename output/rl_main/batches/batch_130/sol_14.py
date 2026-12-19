import re

def move_num(s):
    num_pattern = r'\d+'
    non_num_pattern = r'\D+'
    
    num_parts = re.findall(num_pattern, s)
    non_num_parts = re.findall(non_num_pattern, s)
    
    result = ''.join(non_num_parts) + ''.join(num_parts)
    return result
