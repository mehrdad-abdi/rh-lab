def move_num(s):
    num = ''
    rest = ''
    for char in s:
        if char.isdigit():
            num += char
        else:
            rest += char
    return rest + num
