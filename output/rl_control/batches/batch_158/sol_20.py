def move_num(s):
    num_chars = [char for char in s if char.isdigit()]
    rest_chars = [char for char in s if not char.isdigit()]
    return ''.join(rest_chars + num_chars)
