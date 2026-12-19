def move_num(s):
    # Split the string into parts separated by digits
    parts = [part for part in s.split(' ') if part.isdigit()]
    # Concatenate the non-digit parts and the digit parts
    result = ''.join([' '.join(parts), ''.join(s.split(' ')[len(parts):])])
    return result
