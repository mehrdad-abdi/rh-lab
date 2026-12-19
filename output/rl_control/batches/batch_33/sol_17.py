import re

def move_num(s):
    # Extract all numbers from the string
    nums = re.findall(r'\d+', s)
    # Remove numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append the numbers at the end of the string
    s += ''.join(nums)
    return s
