def move_num(s):
    return ''.join([char for char in s if char.isdigit()]) + ''.join([char for char in s if not char.isdigit()])
