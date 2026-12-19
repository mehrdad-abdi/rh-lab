def move_num(s):
    numbers = [c for c in s if c.isdigit()]
    non_numbers = [c for c in s if not c.isdigit()]
    return ''.join(non_numbers + numbers)
