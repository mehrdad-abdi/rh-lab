import re

def move_num(s):
    non_num_str = re.sub(r'\d+', '', s)  # Remove all digits
    num_str = re.sub(r'\D+', '', s)  # Remove all non-digit characters
    result = non_num_str + num_str  # Concatenate non-digit and digit parts
    return result
