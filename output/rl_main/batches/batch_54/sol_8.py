import re

def move_num(s):
    # Extract all numeric characters
    nums = re.findall(r'\d+', s)
    # Remove numeric characters from the string
    no_nums = re.sub(r'\d+', '', s)
    # Concatenate numeric and non-numeric parts
    return no_nums + ''.join(nums)
