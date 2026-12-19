def move_num(s):
    nums = [char for char in s if char.isdigit()]
    other_chars = [char for char in s if not char.isdigit()]
    return ''.join(other_chars + nums)
