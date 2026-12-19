import re

def move_num(s):
    # Split the string into non-number and number parts
    parts = re.split(r'\d+', s)
    # Join the parts, with non-number parts first
    result = ''.join(parts[1:]) + ''.join(parts[0])
    return result
