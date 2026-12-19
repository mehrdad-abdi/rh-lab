import re

def move_num(s):
    # Split the string into parts before and after the number
    parts = re.split(r'\d+', s)
    # Concatenate the parts back together
    return ''.join(parts)
