import re
import itertools

def move_num(s):
    # Split the string into digits and non-digits
    digits = re.findall(r'\d+', s)
    non_digits = re.findall(r'\D+', s)
    
    # Concatenate the non-digits and the digits
    result = ''.join(itertools.chain(non_digits, digits))
    return result
