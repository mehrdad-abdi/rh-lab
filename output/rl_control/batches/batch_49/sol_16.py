import re

def move_num(s):
    nums = re.findall(r'\d+', s)  # Find all numbers in the string
    other_chars = re.findall(r'\D+', s)  # Find all non-number characters in the string
    return ''.join(other_chars + nums)  # Concatenate the non-number characters with the numbers
