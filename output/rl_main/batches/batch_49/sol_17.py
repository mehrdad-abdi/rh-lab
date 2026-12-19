import re

def move_num(s):
    # Extract numbers from the string
    nums = re.findall(r'\d+', s)
    # Extract non-numeric characters
    non_nums = re.findall(r'\D+', s)
    # Concatenate the non-numeric characters followed by the numbers
    result = ''.join(non_nums + nums)
    return result
