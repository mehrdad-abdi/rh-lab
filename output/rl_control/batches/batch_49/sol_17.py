def move_num(s):
    numbers = [char for char in s if char.isdigit()]
    rest = [char for char in s if not char.isdigit()]
    return ''.join(rest + numbers)
