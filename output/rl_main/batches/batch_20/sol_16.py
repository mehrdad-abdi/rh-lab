import re
def move_num(s):
    pattern = r'\d+'
    numbers = re.findall(pattern, s)
    s = re.sub(pattern, '', s)
    return s + ''.join(numbers)
