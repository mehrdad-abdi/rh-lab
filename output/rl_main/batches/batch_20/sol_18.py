import re

def move_num(s):
    numbers = re.findall(r'\d+', s)
    result = ''.join(s.replace(num, '') for num in numbers)
    return result + ''.join(numbers)
