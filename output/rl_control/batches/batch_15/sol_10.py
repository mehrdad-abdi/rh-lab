def move_num(s):
    nums = ''.join([c for c in s if c.isdigit()])
    non_nums = ''.join([c for c in s if not c.isdigit()])
    return non_nums + nums
