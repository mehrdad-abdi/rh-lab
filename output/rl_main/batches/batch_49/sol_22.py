def move_num(s):
    num = ''
    others = ''
    for char in s:
        if char.isdigit():
            num += char
        else:
            others += char
    return others + num
