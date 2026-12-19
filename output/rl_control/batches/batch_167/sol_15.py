def move_num(s):
    nums = [char for char in s if char.isdigit()]
    rest = [char for char in s if not char.isdigit()]
    return ''.join(rest + nums)
