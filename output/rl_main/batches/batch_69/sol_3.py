import re

def move_num(s):
    nums = re.findall(r'\d+', s)  # Find all sequences of digits in the string
    non_nums = re.findall(r'\D+', s)  # Find all sequences of non-digits in the string
    return ''.join(non_nums + nums)  # Concatenate non-digit sequences followed by digit sequences
