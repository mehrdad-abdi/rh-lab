def move_num(s):
    num_list = [char for char in s if char.isdigit()]
    other_list = [char for char in s if not char.isdigit()]
    return ''.join(num_list) + ''.join(other_list)
