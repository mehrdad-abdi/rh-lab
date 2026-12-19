def move_num(s):
    num_list = [char for char in s if char.isdigit()]
    non_num_list = [char for char in s if not char.isdigit()]
    return ''.join(non_num_list + num_list)
