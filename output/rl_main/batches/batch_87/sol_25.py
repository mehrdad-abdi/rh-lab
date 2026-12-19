import re

def move_num(s):
    # Define a regular expression pattern to find numbers
    num_pattern = re.compile(r'\d+')
    # Find all numbers in the string
    nums = num_pattern.findall(s)
    # Find all non-number characters in the string
    non_num_chars = re.compile(r'\D+')
    non_nums = non_num_chars.findall(s)
    # Remove all numbers from the string
    s = non_num_chars.sub('', s)
    # Add all numbers at the end of the string
    s += ''.join(nums)
    return s
