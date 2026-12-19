def move_num(s):
    num = ''.join(filter(str.isdigit, s))
    non_num = ''.join(filter(lambda x: not x.isdigit(), s))
    return non_num + num
