import re
def move_num(s):
    # Extract all digits from the string
    nums = re.findall(r'\d+', s)
    # Remove all digits from the string
    no_nums = re.sub(r'\d+', '', s)
    # Concatenate the digits at the end of the string
    result = no_nums + ''.join(nums)
    return result
