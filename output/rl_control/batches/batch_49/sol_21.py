import re

def move_num(s):
    num_pattern = r'\d+'
    num_groups = re.findall(num_pattern, s)
    num_length = len(num_groups)
    non_num_part = re.sub(num_pattern, '', s)
    num_part = num_groups[num_length - 1] * num_length
    return non_num_part + num_part
