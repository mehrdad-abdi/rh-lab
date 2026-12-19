import re

def move_num(s):
    num_pattern = r'\d+'
    num_groups = re.findall(num_pattern, s)
    non_num_groups = re.sub(num_pattern, '', s)
    return non_num_groups + ''.join(num_groups)
