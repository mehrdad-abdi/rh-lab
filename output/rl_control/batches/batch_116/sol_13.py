def move_num(s):
    numbers = ''.join(filter(str.isdigit, s))
    others = ''.join(filter(lambda char: not char.isdigit(), s))
    return others + numbers
