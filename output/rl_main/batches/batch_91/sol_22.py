import re

def move_num(s):
    nums = re.findall(r'\d+', s)  # Extract all digits from the string
    chars = re.findall(r'\D+', s)  # Extract all non-digit characters from the string
    return ''.join(chars + nums)  # Concatenate characters and numbers in the desired order
