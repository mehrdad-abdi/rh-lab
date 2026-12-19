def move_num(s):
    return ''.join(filter(lambda c: not c.isdigit(), s)) + ''.join(filter(lambda c: c.isdigit(), s))
