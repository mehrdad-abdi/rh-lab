import re

def move_num(s):
    # Use regular expression to find all numbers in the string
    nums = re.findall(r'\d+', s)
    # Use regular expression to find all non-number characters in the string
    non_nums = re.findall(r'\D+', s)
    # Join the non-number characters and numbers into a single string
    result = ''.join(non_nums + nums)
    return result
