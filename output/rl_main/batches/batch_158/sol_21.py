import re

def move_num(s):
    num_pattern = r'\d+'
    nums = re.findall(num_pattern, s)
    other_chars = re.sub(num_pattern, '', s)
    return ''.join(other_chars + nums)
