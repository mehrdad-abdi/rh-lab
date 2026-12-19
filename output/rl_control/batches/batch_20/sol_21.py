def move_num(s):
    nums = [ch for ch in s if ch.isdigit()]
    rest = [ch for ch in s if not ch.isdigit()]
    return ''.join(rest + nums)
