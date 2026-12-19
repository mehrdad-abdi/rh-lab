def move_num(s):
    nums = ''.join(char for char in s if char.isdigit())
    other_chars = ''.join(char for char in s if not char.isdigit())
    return other_chars + nums
