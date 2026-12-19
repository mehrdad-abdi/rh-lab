import re

def move_num(s):
    nums = re.findall(r'\d+', s)  # Find all numbers in the string
    other_chars = re.findall(r'\D+', s)  # Find all non-number characters in the string
    result = ''.join(other_chars) + ''.join(nums)  # Concatenate non-number characters and numbers
    return result
