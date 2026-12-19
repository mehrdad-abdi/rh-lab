import re

def move_num(s):
    # Find all numbers in the string
    nums = re.findall(r'\d+', s)
    # Remove all numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append all numbers to the end of the string
    return s + ''.join(nums)
