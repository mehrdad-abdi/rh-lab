import re

def move_num(s):
    # Use regular expressions to find all numeric characters
    nums = re.findall(r'\d+', s)
    # Remove all numeric characters from the string
    s_no_nums = re.sub(r'\d+', '', s)
    # Append all numeric characters to the end of the string
    return s_no_nums + ''.join(nums)
