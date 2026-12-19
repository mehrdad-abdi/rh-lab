def move_num(s):
    nums = [char for char in s if char.isdigit()]
    chars = [char for char in s if not char.isdigit()]
    return ''.join(nums + chars)
