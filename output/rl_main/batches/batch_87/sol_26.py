import re

def move_num(s):
    # Find all digits in the string
    digits = re.findall(r'\d+', s)
    # Find all non-digit characters in the string
    non_digits = re.findall(r'\D+', s)
    # Join the non-digit characters with the digits
    result = ''.join(non_digits + digits)
    return result
