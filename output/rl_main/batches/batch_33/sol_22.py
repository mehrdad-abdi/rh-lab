import re

def move_num(s):
    # Extract all numbers from the string
    nums = re.findall(r'\d+', s)
    # Remove all numbers from the string
    s = re.sub(r'\d+', '', s)
    # Add the numbers at the end of the string
    return s + ''.join(nums)
