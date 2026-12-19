import re

def move_num(s):
    num_pattern = r'\d+'
    non_num_pattern = r'\D+'
    
    num_part = re.findall(num_pattern, s)
    non_num_part = re.findall(non_num_pattern, s)
    
    return ''.join(non_num_part + num_part)
