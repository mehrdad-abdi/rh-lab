import re

def move_num(s):
    # Split the string into non-digit and digit parts
    non_digit_part = re.split(r'\d+', s)
    digit_part = re.findall(r'\d+', s)
    
    # Join the parts back together, with digit parts at the end
    result = ''.join(non_digit_part + digit_part)
    return result
