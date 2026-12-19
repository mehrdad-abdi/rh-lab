import re

def move_num(s):
    nums = re.findall(r'\d+', s)  # Extract all numbers from the string
    others = re.findall(r'\D+', s)  # Extract all non-numbers from the string
    return ''.join(others + nums)  # Concatenate the non-numbers followed by the numbers
