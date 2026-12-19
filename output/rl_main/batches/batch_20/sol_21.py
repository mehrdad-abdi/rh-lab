import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    nums = num_pattern.findall(s)
    result = num_pattern.sub('', s)
    for num in nums:
        result += num
    return result
