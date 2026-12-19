def move_num(s):
    num_chars = [char for char in s if char.isdigit()]
    non_num_chars = [char for char in s if not char.isdigit()]
    return ''.join(non_num_chars + num_chars)
