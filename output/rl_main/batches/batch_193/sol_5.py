import re

def move_num(s):
    non_digit_pattern = re.compile(r'\D')
    digit_pattern = re.compile(r'\d')
    
    non_digits = non_digit_pattern.findall(s)
    digits = digit_pattern.findall(s)
    
    result = ''.join(non_digits + digits)
    return result
