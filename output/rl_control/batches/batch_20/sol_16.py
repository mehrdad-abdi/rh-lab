import re

def move_num(s):
    # Find all the numbers in the string
    nums = re.findall(r'\d+', s)
    # Remove the numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append the numbers to the end of the string
    return s + ''.join(nums)
