def move_num(s):
    numbers = ''.join([c for c in s if c.isdigit()])
    non_numbers = ''.join([c for c in s if not c.isdigit()])
    return non_numbers + numbers
