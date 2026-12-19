import re

def move_num(s):
    # Extract all numbers from the string
    nums = re.findall(r'\d+', s)
    # Remove all numbers from the string
    non_nums = re.sub(r'\d+', '', s)
    # Concatenate the non-numbers and the numbers
    return non_nums + ''.join(nums)
