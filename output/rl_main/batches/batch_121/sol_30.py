import re

def move_num(s):
    non_num_str = re.sub(r'\d', '', s)  # Remove all digits
    num_str = re.sub(r'\D', '', s)  # Remove all non-digits
    return non_num_str + num_str
