def move_num(s):
    num_str = ''.join([char for char in s if char.isdigit()])
    non_num_str = ''.join([char for char in s if not char.isdigit()])
    return non_num_str + num_str
