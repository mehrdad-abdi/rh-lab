def move_num(s):
    numbers = [char for char in s if char.isdigit()]
    non_numbers = [char for char in s if not char.isdigit()]
    return ''.join(non_numbers + numbers)
