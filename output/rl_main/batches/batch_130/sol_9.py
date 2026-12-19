import re

def move_num(s):
    num_pattern = r'\d+'
    non_num_pattern = r'\D+'
    
    num_list = re.findall(num_pattern, s)
    non_num_list = re.findall(non_num_pattern, s)
    
    result = ''.join(non_num_list) + ''.join(num_list)
    return result
