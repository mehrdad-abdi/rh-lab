def move_num(s):
    num_list = [char for char in s if char.isdigit()]
    other_list = [char for char in s if not char.isdigit()]
    return ''.join(other_list + num_list)
